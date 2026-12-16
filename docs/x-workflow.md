# X workflow — @TranMinh230

Mục tiêu (từ 27/11/2026): xây X theo kiểu build-in-public bằng tiếng Anh; tháng đầu không gắn link sản phẩm. Từ 12/12/2026 nội dung chuyển sang chủ đề **Grok Bot**.

## Luật chung
- Bot **chỉ soạn nháp**. Đăng khi anh bấm thẻ nháp, hoặc anh nói rõ "đăng đi".
- Mỗi nháp một tin riêng, kèm thẻ nháp (draft card) hoặc intent link để anh đăng một chạm:
  - Reply: `https://x.com/intent/post?in_reply_to=<id>&text=<urlencoded>`
  - Bài gốc: `https://x.com/intent/post?text=<urlencoded>`
- Không tự reply, like, follow, DM.
- Hook claim chỉ được nói: "12 of 21 recursive-delete spellings blocked, 0 safe commands blocked".
- Không bịa số liệu; số bot/usage cần anh xác nhận.

## 1. Reply scout — [routines/x-reply-opportunities.md](../routines/x-reply-opportunities.md)
- Chiến lược (từ 11/12/2026): 3–5 reply/ngày, bài từ tài khoản 2K–20K followers, reply khi bài mới < ~30 phút.
- Lịch: 9:00, 20:00, 22:00 → từ 16/12/2026 giảm còn **9:00 và 20:00**, có luật thoát nhanh khi không có gì mới.
- File: `/home/box/x-reply-scout/`
  - `accounts.md`: tài khoản hay ra bài tốt ([copy](../scripts/x-reply-scout/accounts.md)).
  - `daily_picks.txt`: đếm số pick mỗi ngày.
  - `sent.txt`: id bài đã gửi cho anh (chống trùng).
  - `trend-log.jsonl`: log mọi bài trong phạm vi ([README](../scripts/x-reply-scout/README-trend-log.md)); Marketing scout đọc để phân tích trend.
  - Bài được chọn cũng ghi vào Google Sheet của Marketing scout, tab "Posts".
- Mỗi pick: một reply tiếng Anh < 280 ký tự, dựa trên trải nghiệm thật, không link/hashtag.
- Routine gửi batch cho phiên chính → phiên chính hiện từng nháp kèm card + intent link.

## 2. Báo comment/mention — [routines/x-comment-alert.md](../routines/x-comment-alert.md)
- Lịch: 8:00, 12:00, 16:00, 20:00 (từ 09/12/2026; trước đó mỗi 2 giờ).
- Đọc `/workspace/x-mentions-watch/last_seen_id.txt`, lấy mention/reply mới hơn, bỏ spam và bài của chính anh.
- Có mới: báo anh (ai viết, giờ Saigon, trích dẫn, tóm tắt 1 dòng tiếng Việt, link, gợi ý reply). Không có: im lặng.

## 3. Nháp bài gốc buổi tối — [routines/daily-x-original-post.md](../routines/daily-x-original-post.md)
- 21:00 hằng ngày, một bài tiếng Anh dạng list/reading-list, ưu tiên góc Grok Bot (org chart đội bot, luật handoff, tiết kiệm usage/event trigger, bot quên luật, Grok vs Dots/Duet).
- Nguồn: PR mới merge trong one-brain + hoạt động thật của đội bot.
- Media: ảnh (card/diagram) + clip 2–3 giây kiểu "system" tuỳ chọn, tạo bằng Pillow + ffmpeg (H.264, yuv420p, < 5MB) trong `/workspace/x-daily-posts/`. Script: [scripts/x-visuals/stills.py](../scripts/x-visuals/stills.py), [anim.py](../scripts/x-visuals/anim.py).
- Log nháp để tránh lặp: [scripts/x-daily-posts-drafts.md](../scripts/x-daily-posts-drafts.md).

## 4. Watcher cho Claude Code (chưa cài)
[scripts/x-mention-watch-claude/](../scripts/x-mention-watch-claude/): bản nháp workflow để Claude Code tự canh mention X bằng X API (`X_BEARER_TOKEN` trong file env riêng). Chưa cài trên Mac/yna vì cần credit X API (tốn tiền, chưa được duyệt).
