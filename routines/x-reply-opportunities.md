# X reply opportunities for @TranMinh230

> Nguồn: export prompt + trigger ngày 16/12/2026 (dạng tóm tắt prompt, không phải nguyên văn). Webhook URL/secret đã bỏ; id đã che.

- **Trigger:** lịch 9:00 và 20:00 Asia/Saigon hằng ngày (linh hoạt ±15 phút).
- **Gửi kết quả:** chat Grok Bot của anh Minh (qua wake parent).

## Prompt (tóm tắt)
- Tìm 3–5 bài mới/ngày (< 30 phút tuổi) từ tài khoản 2K–20K followers về Grok Bot / Grok Build / Grok for Builders / so sánh Dots-Duet (dự phòng: Claude Code, AI agents, hooks); loại n8n.
- File giới hạn ngày `daily_picks.txt`, tối đa 3 pick mỗi lượt.
- Log mọi bài trong phạm vi vào `trend-log.jsonl` (scanned_at, post_id, url, author_handle, author_followers, created_at, age_minutes, lang, text, has_media, like/reply/repost/quote/bookmark/impression counts, topic_tags, hook_style, is_tip_post, picked_for_reply).
- Thêm bài được chọn vào Google Sheet của Marketing scout, tab "Posts" (Ngày log, Link, Tác giả, Followers, Giờ đăng, Chủ đề, Kiểu hook, Câu mở đầu, Có media, Impressions, Likes, Replies, Reposts, Bookmarks, Nguồn, Đã reply?, Ghi chú).
- Mỗi pick soạn một reply tiếng Anh (< 280 ký tự, trải nghiệm thật, không link/hashtag). Chỉ dùng dữ kiện được phép: orchestrator + các Grok Bot chuyên trách; routine chỉ soạn nháp, anh tự đăng; hook "12 of 21 recursive-delete spellings blocked, 0 safe commands blocked".
- Gửi batch cho phiên chính; phiên chính hiện từng nháp dạng X draft card + intent link.
- Không bao giờ post/like/follow/DM. Thoát nhanh khi không có bài mới.
