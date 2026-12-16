# scripts/

Bản copy mã nguồn từ box (đã scrub). Đường dẫn gốc ghi trong từng mục.

| Thư mục | Gốc trên box | Nội dung |
|---|---|---|
| telegram-bridge/ | /home/box/telegram-bridge/ | send.py, poller.py (cũ), watchdog, cutover/rollback, relay Worker Cloudflare, tài liệu relay/burst/prompt gọn |
| slack-buttons/ | /home/box/sand-data/claude-grok/slack-buttons/ | Nút Duyệt/Từ chối trên Slack #claude-grok (Socket Mode) |
| jobs/ | /home/box/san-job/ | Script quét job LinkedIn, VietnamWorks, CareerViet, 123job, JSON-LD |
| x-reply-scout/ | /home/box/x-reply-scout/ | Danh sách tài khoản, README trend log |
| x-visuals/ | /workspace/x-daily-posts/alt-2026-12-12/ | stills.py, anim.py tạo ảnh/clip cho bài X |
| x-daily-posts-drafts.md | /workspace/x-daily-posts/drafts.md | Log nháp bài gốc |
| x-mention-watch-claude/ | /workspace/claude-x-watch/ | Watcher mention X cho Claude Code (chưa cài) |
| learning/ | /home/box/eo-ghi-chu/ | Script transcript YouTube / VTT → text của bot èo |
| handbook-grok-for-claude/ | /workspace/grok-agentic-handbook/ | Sổ tay Tiểu Mỹ viết cho Claude Code (28/11/2026) |

Lưu ý: `poller.py` dùng header `Authorization: Bearer $ROUTINE_WEBHOOK_SECRET_2A9B3CF416F5`; Worker mới dùng chữ ký HMAC với `$RELAY_SECRET`.
