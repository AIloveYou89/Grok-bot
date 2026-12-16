#!/usr/bin/env python3
"""Post an Approve/Reject button message as Tieu My Grok."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

# Import client without logging tokens.
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

NOTE = "Nút chỉ là tín hiệu thôi; việc Claude cần duyệt vẫn phải duyệt trong Claude Code trên Mac."


def build_blocks(text: str, request_id: str) -> list:
    body = f"{text}\n_{NOTE}_"
    return [
        {
            "type": "section",
            "text": {"type": "mrkdwn", "text": body},
        },
        {
            "type": "actions",
            "block_id": "approval_actions",
            "elements": [
                {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "Duyệt", "emoji": True},
                    "style": "primary",
                    "action_id": "approve",
                    "value": request_id,
                },
                {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "Từ chối", "emoji": True},
                    "style": "danger",
                    "action_id": "reject",
                    "value": request_id,
                },
            ],
        },
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Post Approve/Reject buttons to Slack")
    parser.add_argument("--channel", required=True)
    parser.add_argument("--thread-ts", required=True)
    parser.add_argument("--request-id", required=True)
    parser.add_argument("--text", required=True)
    args = parser.parse_args()

    token = os.environ.get("SLACK_TIEUMY_BOT_TOKEN")
    if not token:
        print("ERROR: SLACK_TIEUMY_BOT_TOKEN is not set", file=sys.stderr)
        return 1

    client = WebClient(token=token)
    fallback = f"{args.text}\n{NOTE}"
    try:
        resp = client.chat_postMessage(
            channel=args.channel,
            thread_ts=args.thread_ts,
            text=fallback,
            blocks=build_blocks(args.text, args.request_id),
        )
    except SlackApiError as e:
        err = None
        if e.response is not None:
            try:
                err = e.response.get("error")
            except Exception:
                err = None
        print(json.dumps({"ok": False, "error": err or "slack_api_error"}), file=sys.stderr)
        return 1
    except Exception as e:
        print(json.dumps({"ok": False, "error": type(e).__name__}), file=sys.stderr)
        return 1

    print(json.dumps({"ok": True, "ts": resp.get("ts"), "channel": resp.get("channel")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
