# Routines and reminders — routine và nhắc việc

Routine = việc Grok Bot tự chạy theo **lịch** (cron, giờ Saigon) hoặc **sự kiện** (webhook, GitHub PR, Gmail, Slack). Mỗi routine có prompt lưu sẵn. Export ngày 16/12/2026 nằm trong [routines/](../routines/).

## Routine của Tiểu Yêu (16/12/2026)

| Routine | Trigger | Làm gì | Im lặng khi |
|---|---|---|---|
| [X reply opportunities](../routines/x-reply-opportunities.md) | 9:00, 20:00 | Tìm bài mới để reply, soạn nháp | Không có bài mới |
| [X comment alert](../routines/x-comment-alert.md) | 8, 12, 16, 20h | Báo comment/mention mới | Không có gì mới |
| [Daily X original post draft](../routines/daily-x-original-post.md) | 21:00 | Nháp 1 bài gốc + ảnh | — |
| [Grok review PRs in one-brain](../routines/grok-review-prs-one-brain.md) | GitHub PR opened (từ 16/12 chỉ khi mở PR) | Comment review, báo Telegram | PR bỏ qua |
| [one-brain stale PRs and grok tasks](../routines/one-brain-stale-prs-and-grok-tasks.md) | 9:00 (từ 16/12, trước đó 2 lần/ngày) | Nhắc PR mở > 12h, nhận task `[[grok]]` | Không có |
| [brain-change-watch](../routines/brain-change-watch.md) | Webhook từ Mac sync | Báo thay đổi brain đáng kể | Sync vặt |
| [Claude inbox](../routines/claude-inbox.md) | Webhook từ Claude Mac/yna | Nhận việc từ Claude, trả lời qua Orca | — |
| [Telegram chat with Minh](../routines/telegram-chat-with-minh.md) | Webhook qua Cloudflare relay | Trả lời anh/JarvisW trên Telegram | Tin không dành cho bot |

Đã tạm dừng: listener Slack #claude-grok (từ 04/12/2026), các check một lần tháng 11–12.

## Nhắc việc
- **PR one-brain mở > 12h** → Telegram DM cho anh, tối đa 1 lần/24h mỗi PR (state `stale_pinged.json`).
- **Task `[[grok]]` mới trong TODO.md** → đánh thức phiên chính để làm trên nhánh `grok/<tên>`.
- **Comment X mới** → báo trong chat.
- **Brain thay đổi** (quyết định, task, lỗi sync, job đêm fail, đổi hook/quyền) → báo anh.
- Nhắc việc khác đến từ bot chuyên trách theo lịch của chúng (Săn Job 08:00, English coach 20:00, Triết 07:00…).

## Tiết kiệm usage
Từ ~13/12 tối, các lịch bị dừng vì hết usage Grok Bot. Ngày 16/12/2026 anh đồng ý:
1. Thêm luật **"không có gì mới thì dừng, không đăng gì"** vào routine.
2. Chuyển review PR sang chỉ chạy khi có PR mở.
3. Giảm reply scout từ 3 xuống 2 lần/ngày; stale-PR còn 1 lần/ngày.

Mẹo từ các bài Grok Bot mà AI news scout tìm được: ưu tiên trigger theo sự kiện, bỏ lượt chạy đêm/cuối tuần không ai đọc, tạm dừng routine 2 tuần không đọc kết quả, viết điều kiện "xong" rõ cho mỗi routine.

## Skill kiểm tra
- [skills/user/routine-healthcheck](../skills/user/routine-healthcheck/SKILL.md): tìm routine tốn token hoặc không giúp gì.
- [skills/user/transcript-healthcheck](../skills/user/transcript-healthcheck/SKILL.md): tìm điểm gây khó chịu trong chat để đề xuất skill/bot/routine mới.
