#!/usr/bin/env python3
"""Send a plain-text Telegram message as @Tieu_Grok_bot and log the 'out' line(s).
Usage: python3 send.py --chat <id> [--reply-to <msg_id>] [--chat-type group|private]
                       [--chat-title T] [--dry-run]   < reply text on stdin
Prints only the sent message_id(s), one per line (dry-run: DRY-RUN lines, nothing sent/logged)."""
import argparse, json, os, sys, urllib.request, urllib.error, pathlib
from datetime import datetime, timezone, timedelta

HIST = pathlib.Path("/home/box/telegram-bridge/history.jsonl")
LIMIT = 4000

def split(text, n=LIMIT):
    parts = []
    while len(text) > n:
        cut = text.rfind("\n", 0, n)
        if cut < n // 2:
            cut = text.rfind(" ", 0, n)
        if cut < n // 2:
            cut = n
        parts.append(text[:cut].rstrip("\n"))
        text = text[cut:].lstrip("\n")
    if text.strip() or not parts:
        parts.append(text)
    return parts

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chat", required=True)
    ap.add_argument("--reply-to", type=int)
    ap.add_argument("--chat-type", choices=["group", "private"])
    ap.add_argument("--chat-title")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    text = sys.stdin.read().replace("\\n", "\n").strip()
    if not text:
        sys.exit("empty text")
    chat_id = int(a.chat) if a.chat.lstrip("-").isdigit() else a.chat
    tz = timezone(timedelta(hours=7))
    for i, part in enumerate(split(text)):
        if a.dry_run:
            print(f"DRY-RUN part={i+1} chars={len(part)} chat={chat_id} reply_to={a.reply_to if i == 0 else None}")
            continue
        body = {"chat_id": chat_id, "text": part}
        if a.reply_to and i == 0:
            body["reply_parameters"] = {"message_id": a.reply_to, "allow_sending_without_reply": True}
        req = urllib.request.Request(
            f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
            data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=30))
        except urllib.error.HTTPError as e:
            sys.exit(f"sendMessage failed: HTTP {e.code}")
        except Exception as e:
            sys.exit(f"sendMessage failed: {type(e).__name__}")
        mid = r["result"]["message_id"]
        line = {"direction": "out", "ts": datetime.now(tz).isoformat(), "chat_id": chat_id,
                "chat_type": a.chat_type, "chat_title": a.chat_title, "from_username": "Tieu_Grok_bot",
                "message_id": mid, "reply_to_message_id": a.reply_to if i == 0 else None, "text": part}
        line = {k: v for k, v in line.items() if v is not None}
        with open(HIST, "a") as f:
            f.write(json.dumps(line, ensure_ascii=False) + "\n")
        print(mid)

main()
