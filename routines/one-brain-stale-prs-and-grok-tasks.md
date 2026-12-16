# one-brain stale PRs and grok tasks

> Nguồn: export prompt + trigger ngày 16/12/2026 (dạng tóm tắt prompt, không phải nguyên văn). Webhook URL/secret đã bỏ; id đã che.

- **Trigger:** lịch 9:00 Saigon hằng ngày (16/12 đổi từ 2 lần/ngày).

## Prompt (tóm tắt)
- PR mở > 12h → Telegram DM (tối đa 1 lần/24h mỗi PR, state `stale_pinged.json`).
- Mục mới trong TODO.md gắn `[[grok]]` (state `grok_tasks_seen.json`) → đánh thức phiên chính để orchestrator làm trên nhánh `grok/<tên>` và mở PR cho Claude/Codex review.
- Chỉ đọc; im lặng khi không có gì.
