# State files — định dạng file trạng thái/log

Các file này **không** được copy vào repo (chứa lịch sử chat, id). Dưới đây là định dạng với **ví dụ giả**.

## telegram-bridge/history.jsonl
Mỗi dòng một JSON, giờ +07:00.
```json
{"ts": "2026-12-09T14:45:14+07:00", "direction": "in", "chat_id": -1000000000001, "chat_title": "Example Group", "chat_type": "group", "from_id": 100000001, "from_username": "example_user", "message_id": 12, "text": "xin chào"}
{"ts": "2026-12-09T14:45:36+07:00", "direction": "out", "chat_id": -1000000000001, "chat_title": "Example Group", "chat_type": "group", "from_username": "Tieu_Grok_bot", "message_id": 13, "reply_to_message_id": 12, "text": "dạ em đây"}
```
Dòng "out" được `send.py` ghi; poller cũ dùng nó để tắt "typing".

## telegram-bridge/loopguard.json (poller cũ)
```json
{"day": "2026-12-09", "daily": 2, "depth": {"-1000000000001": 1}, "last": {"jarvism_joo_bot": 1765260000.0}, "seen": {"<sha1>": 1765260000.0}}
```
Worker dùng KV với key `seen:<sha1>`, `last:<bot>`, `depth:<chat>`, `daily:<ngày>`, `u:<update_id>`.

## telegram-bridge/ các file khác
- `allowed_chat_id.txt`: user id Telegram của anh Minh (đã che).
- `offset.txt`: offset getUpdates của poller cũ.
- `seen_chats.txt`: tin bị bỏ qua (chat, uid, username, 40 ký tự đầu).

## x-reply-scout/trend-log.jsonl
```json
{"scanned_at": "2026-12-13T09:13:00+07:00", "post_id": "1000000000000000001", "url": "https://x.com/example/status/1000000000000000001", "author_handle": "example", "author_followers": 5000, "created_at": "2026-12-13T09:00:00Z", "age_minutes": 13, "lang": "en", "text": "...", "has_media": false, "like_count": 10, "reply_count": 2, "repost_count": 1, "quote_count": 0, "bookmark_count": 3, "impression_count": 800, "topic_tags": ["grok-bot"], "hook_style": "question", "is_tip_post": true, "picked_for_reply": true}
```

## x-reply-scout/daily_picks.txt
```
2026-12-11 5
2026-12-12 5
```

## x-reply-scout/sent.txt
Mỗi dòng một post id đã gửi cho anh.

## x-mentions-watch/last_seen_id.txt
Một dòng: id mention mới nhất đã xem.

## one-brain-watch/stale_pinged.json
```json
{"23": "2026-12-10T21:23:31+07:00", "27": "2026-12-10T09:22:35+07:00"}
```
(số PR → lần nhắc gần nhất)

## one-brain-watch/grok_tasks_seen.json
Danh sách id task `[[grok]]` đã nhận.

## san-job/da-gui.md
```
# Đã gửi (link | ngày gửi)
2026-12-04 | https://www.linkedin.com/jobs/view/1000000001 | Example Co – Sales Manager
```

## claude-grok/approvals.jsonl
```json
{"ts": "1700000000.000100", "channel": "<CLAUDE_GROK_SLACK_CHANNEL_ID>", "thread_ts": "1700000000.000001", "request_id": "req-001", "decision": "approve", "user": "<MINH_SLACK_USER_ID>", "time": "2026-11-20T10:00:00+07:00"}
```

## claude-grok/claude_jobs_<ngày>.count
Số việc do Claude kích hoạt trong ngày (giới hạn 15).
