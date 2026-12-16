# Scraping news — tin tức

## AI news scout
- Lịch: 07:30 và 21:30 (12 giờ gần nhất), cộng cảnh báo tin nóng theo giờ.
- Nguồn: X public search qua connector (không dùng trình duyệt). 5 mảng: tài khoản chính thức của lab/founder (OpenAI, Anthropic, DeepMind, xAI, Meta AI, Mistral, DeepSeek, Qwen); model và agent tool mới; AI Trung Quốc (`lang:zh`); bảo mật agent (prompt injection, MCP, jailbreak); robotics. Mảng thứ 6 "tips" ghi vào tab riêng.
- Từ 26/11/2026 theo dõi thêm founder các hãng AI lớn, gắn cờ promo tool, free credit, giveaway có hạn; đề xuất thêm Hacker News, Reddit AI coding, Product Hunt, newsletter TLDR AI, Ben's Bites, Latent Space (phía yna).
- Output: 7 dòng vào Google Sheet "AI news on X" (Date, Run, Rank, Lane, Summary tiếng Việt, Link); Tips tab; Alerts tab để không báo trùng.
- Chỉ nhắn anh khi có tin thật lớn (frontier model mới, launch lớn, lỗ hổng agent nghiêm trọng).
- Nhận research theo yêu cầu qua agent-to-agent (ví dụ 16/12/2026: tìm bài dùng Grok Bot hiệu quả).
- Dữ liệu tìm kiếm cũ trên box: `/workspace/xscout/`, `/workspace/ai-alert-1600/`, `/workspace/xlog/` (chỉ là kết quả, không có script scraper riêng đáng kể; `/workspace/xlog/*.py` là script xử lý dữ liệu nhỏ).

## Macro scout
- Lịch: 07:45 (và 21:45 trước đây), tin 24 giờ về kinh tế, chính trị, tài chính, kinh doanh, AI economy.
- Nguồn: X public search tài khoản chính thức + WebSearch/WebFetch nguồn gốc (ngân hàng trung ương, bộ, sàn, Reuters, Bloomberg, FT, WSJ, báo Việt). Mỗi tin ≥ 2 nguồn độc lập.
- Mỗi tin có "Nhận định (phân tích, không phải sự thật)" kèm khung thời gian, độ tin cậy, tín hiệu bác bỏ.
- Output: Google Sheet "Macro news". Chỉ nhắn khi tin làm thị trường chuyển động. Không đưa lời khuyên mua/bán.
- Danh sách nguồn chi tiết nằm trong `/workspace/macro-yna/nguon-macro.md` (tài liệu của bot macro trên yna, không copy vì thuộc luồng yna).

## brain-change-watch
Không phải scrape: nhận webhook khi brain chung (Mac → yna) thay đổi, lọc thay đổi đáng kể rồi báo anh bằng tiếng Việt.

## Học từ YouTube / khóa học
Bot èo dùng script lấy transcript YouTube và chuyển VTT sang text: [scripts/learning/](../scripts/learning/) (`yt.py`, `vtt_sang_text.py`, `luu_ban_hoc.py`). Gặp HTTP 429 thì dừng, không dùng cookie của anh.
