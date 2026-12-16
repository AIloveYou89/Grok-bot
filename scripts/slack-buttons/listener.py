#!/usr/bin/env python3
"""Socket Mode listener for Tieu My Grok Approve/Reject buttons."""

from __future__ import annotations

import fcntl
import json
import logging
import os
import re
import signal
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

ALLOWED_USER = "<MINH_SLACK_USER_ID>"
def _tz():
    try:
        return ZoneInfo("Asia/Bangkok")
    except Exception:
        return timezone(timedelta(hours=7))


TZ = _tz()
BASE_DIR = Path(__file__).resolve().parent
APPROVALS_PATH = BASE_DIR.parent / "approvals.jsonl"
PID_PATH = BASE_DIR / "listener.pid"
TOKEN_RE = re.compile(r"xox[baprs]-[A-Za-z0-9-]+|xapp-[A-Za-z0-9-]+")

DECISION_LABELS = {
    "approve": "duyệt",
    "reject": "từ chối",
}
DECISION_LINES = {
    "approve": "✅ Anh Minh đã duyệt lúc {t}",
    "reject": "❌ Anh Minh đã từ chối lúc {t}",
}


class RedactTokensFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        try:
            record.msg = TOKEN_RE.sub("[REDACTED]", str(record.msg))
            if record.args:
                if isinstance(record.args, dict):
                    record.args = {
                        k: TOKEN_RE.sub("[REDACTED]", str(v)) if isinstance(v, str) else v
                        for k, v in record.args.items()
                    }
                else:
                    record.args = tuple(
                        TOKEN_RE.sub("[REDACTED]", a) if isinstance(a, str) else a
                        for a in record.args
                    )
        except Exception:
            pass
        return True


def setup_logging() -> logging.Logger:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")
    )
    handler.addFilter(RedactTokensFilter())
    root = logging.getLogger()
    root.handlers.clear()
    root.addHandler(handler)
    root.setLevel(logging.INFO)
    # Keep Slack SDK from being too noisy, and never log auth headers.
    logging.getLogger("slack_sdk.web.base_client").setLevel(logging.WARNING)
    return logging.getLogger("slack-buttons")


log = setup_logging()
_decided_lock = threading.Lock()
_decided: set[tuple[str, str]] = set()


def load_decided() -> None:
    if not APPROVALS_PATH.exists():
        return
    try:
        with APPROVALS_PATH.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                channel = row.get("channel")
                ts = row.get("ts")
                if channel and ts:
                    _decided.add((channel, ts))
    except OSError as e:
        log.warning("could not read approvals file: %s", type(e).__name__)


def append_approval(row: dict) -> None:
    APPROVALS_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(row, ensure_ascii=False) + "\n"
    with APPROVALS_PATH.open("a", encoding="utf-8") as f:
        fcntl.flock(f.fileno(), fcntl.LOCK_EX)
        try:
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)


def now_parts() -> tuple[str, str]:
    now = datetime.now(TZ)
    return now.strftime("%H:%M"), now.isoformat()


def replace_actions_with_status(blocks: list | None, status: str) -> list:
    status_block = {
        "type": "context",
        "elements": [{"type": "mrkdwn", "text": status}],
    }
    if not blocks:
        return [status_block]
    new_blocks = []
    replaced = False
    for block in blocks:
        if block.get("type") == "actions":
            if not replaced:
                new_blocks.append(status_block)
                replaced = True
            continue
        new_blocks.append(block)
    if not replaced:
        new_blocks.append(status_block)
    return new_blocks


def handle_decision(ack, body, client, decision: str) -> None:
    ack()
    user = (body.get("user") or {}).get("id") or ""
    channel = (body.get("channel") or {}).get("id") or ""
    message = body.get("message") or {}
    ts = message.get("ts") or body.get("message_ts") or ""
    thread_ts = message.get("thread_ts") or body.get("container", {}).get("thread_ts")
    actions = body.get("actions") or []
    request_id = actions[0].get("value") if actions else ""

    if not user:
        log.warning("click missing user, ignored")
        return

    if user != ALLOWED_USER:
        try:
            client.chat_postEphemeral(
                channel=channel or body.get("container", {}).get("channel_id"),
                user=user,
                text="chỉ anh Minh duyệt được",
            )
        except Exception as e:
            log.warning("ephemeral reply failed: %s", type(e).__name__)
        log.info("ignored click from non-owner user_id=%s", user)
        return

    if not channel or not ts:
        log.warning("click missing channel/ts, ignored")
        return

    key = (channel, ts)
    with _decided_lock:
        already = key in _decided
        if not already:
            _decided.add(key)

    if already:
        try:
            client.chat_postEphemeral(
                channel=channel,
                user=user,
                text="Tin này đã được xử lý rồi anh ơi.",
            )
        except Exception as e:
            log.warning("already-decided ephemeral failed: %s", type(e).__name__)
        log.info("duplicate click on ts=%s ignored", ts)
        return

    hhmm, iso_time = now_parts()
    status = DECISION_LINES[decision].format(t=hhmm)
    new_blocks = replace_actions_with_status(message.get("blocks"), status)
    original_text = message.get("text") or ""
    fallback = f"{original_text}\n{status}".strip()

    try:
        client.chat_update(channel=channel, ts=ts, text=fallback, blocks=new_blocks)
    except Exception as e:
        with _decided_lock:
            _decided.discard(key)
        log.exception("chat.update failed: %s", type(e).__name__)
        return

    row = {
        "ts": ts,
        "channel": channel,
        "thread_ts": thread_ts,
        "request_id": request_id,
        "decision": decision,
        "user": user,
        "time": iso_time,
    }
    try:
        append_approval(row)
    except Exception:
        log.exception("failed to write approvals.jsonl")

    log.info(
        "recorded decision=%s request_id=%s ts=%s channel=%s",
        decision,
        request_id,
        ts,
        channel,
    )


def require_tokens() -> None:
    if not os.environ.get("SLACK_TIEUMY_BOT_TOKEN"):
        log.error("SLACK_TIEUMY_BOT_TOKEN is not set")
        sys.exit(1)
    if not os.environ.get("SLACK_TIEUMY_APP_TOKEN"):
        log.error("SLACK_TIEUMY_APP_TOKEN is not set")
        sys.exit(1)


def write_pid() -> None:
    PID_PATH.write_text(str(os.getpid()), encoding="utf-8")


def clear_pid() -> None:
    try:
        if PID_PATH.exists() and PID_PATH.read_text(encoding="utf-8").strip() == str(os.getpid()):
            PID_PATH.unlink()
    except OSError:
        pass


def main() -> None:
    require_tokens()
    load_decided()
    write_pid()

    app = App(
        token=os.environ["SLACK_TIEUMY_BOT_TOKEN"],
        token_verification_enabled=True,
        signing_secret=None,
    )

    @app.action("approve")
    def on_approve(ack, body, client):
        handle_decision(ack, body, client, "approve")

    @app.action("reject")
    def on_reject(ack, body, client):
        handle_decision(ack, body, client, "reject")

    # Ack any other interactive payloads so Slack does not retry them.
    @app.action(re.compile(r"^(?!approve$|reject$).+"))
    def on_other_actions(ack, body, logger):
        ack()
        action_id = (body.get("actions") or [{}])[0].get("action_id")
        logger.info("acked unhandled action_id=%s", action_id)

    handler = SocketModeHandler(app, os.environ["SLACK_TIEUMY_APP_TOKEN"])

    def shutdown(signum, _frame):
        log.info("received signal %s, shutting down", signum)
        try:
            handler.close()
        except Exception:
            pass
        clear_pid()
        sys.exit(0)

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)

    def run_handler():
        try:
            handler.start()
        except Exception as e:
            # Do not stringify exception if it might include request headers.
            log.error("socket handler exited: %s", type(e).__name__)
            err = getattr(e, "response", None)
            slack_err = None
            if isinstance(err, dict):
                slack_err = err.get("error")
            else:
                slack_err = getattr(e, "error", None) or getattr(err, "get", lambda *_: None)("error") if err else None
            if slack_err:
                log.error("slack_error=%s", slack_err)
            os._exit(1)

    t = threading.Thread(target=run_handler, name="socket-mode", daemon=False)
    t.start()

    connected = False
    for _ in range(80):
        client = getattr(handler, "client", None)
        if client is not None and getattr(client, "is_connected", lambda: False)():
            connected = True
            break
        if not t.is_alive():
            break
        time.sleep(0.1)

    if not connected:
        log.error("SOCKET_CONNECT_FAILED")
        clear_pid()
        os._exit(1)

    log.info("SOCKET_CONNECTED")
    t.join()
    clear_pid()


if __name__ == "__main__":
    main()
