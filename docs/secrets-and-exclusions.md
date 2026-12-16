# Secrets and exclusions

## Đã che (scrub)
| Giá trị | Thay bằng |
|---|---|
| Telegram user id của anh Minh (worker.js, poller, RELAY.md, routine-prompt-lean.md) | `<MINH_TELEGRAM_USER_ID>` |
| URL webhook routine Telegram (worker.js, poller.py, deploy-nosecrets.js) | `$TELEGRAM_ROUTINE_WEBHOOK_URL` |
| URL workers.dev của relay | `<RELAY_WORKER_URL>` |
| KV namespace id | `<KV_NAMESPACE_ID>` |
| Slack user id của anh trong listener.py | `<MINH_SLACK_USER_ID>` |

Secret chỉ xuất hiện dưới dạng tên biến env: `$TELEGRAM_BOT_TOKEN`, `$RELAY_SECRET`, `$SLACK_TIEUMY_BOT_TOKEN`, `$SLACK_TIEUMY_APP_TOKEN`, `$ROUTINE_WEBHOOK_SECRET_*`, `X_BEARER_TOKEN`.

## Không copy
- Log/history/state: `history.jsonl`, `trend-log.jsonl`, `sent.txt`, `daily_picks.txt`, `last_seen_id.txt`, `stale_pinged.json`, `loopguard.json`, `seen_chats.txt`, `offset.txt`, `allowed_chat_id.txt`, `approvals.jsonl`, `*.log`, `*.pid` — xem [state-files.md](state-files.md).
- Bản backup `*.bak*`, `__pycache__`, `.venv`.
- Dữ liệu job thô (HTML, JSON, `d_*.txt`, `da-gui.md`, ghi chú quét).
- Media: ảnh PNG, GIF, MP4.
- Dữ liệu/nội dung liên quan shop hoặc công ty cũ; tên công ty cũ trong bản sao sổ tay đã đổi thành "công ty cũ".
- `/workspace/macro-yna/nguon-macro.md` (tài liệu bot macro trên yna) và notes khóa học của èo (`/home/box/eo-ghi-chu/`, chỉ nhắc tới).
