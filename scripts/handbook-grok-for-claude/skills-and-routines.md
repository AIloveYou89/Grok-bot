# Skill và routine / Skills and routines

Danh sách ngắn những việc Grok hay dùng khi làm với Claude. Mỗi mục một dòng.
Grok còn nhiều skill có sẵn khác (lịch, mua sắm, đặt chỗ…); không liệt kê hết ở đây.

## Connector và công cụ / Connectors and tools

- **Web search & fetch** — tìm và đọc trang công khai
- **X đọc** (namespace `x`) — đọc mentions, bài viết, tìm bài
- **X nháp** (`user-X`, tạo post) — tạo thẻ nháp; anh Minh bấm mới đăng
- **Gmail** (cá nhân và work) — đọc và tìm mail
- **Google Drive** (cá nhân và work) — tìm, đọc, tổ chức file
- **Google Docs** — soạn hoặc sửa doc
- **Google Calendar** — xem lịch; đọc trước khi đề xuất giờ hẹn
- **Notion** — tìm, đọc, tạo page hoặc task khi được nhờ
- **Slack** — đọc; đăng `#claude-grok` bằng app Tieu My Grok (không đăng bằng connector, vì tin sẽ ra tên anh)
- **Upwork** — đọc việc và hồ sơ; không nộp proposal, không tiêu Connects, không nhắn client
- **GitHub / Cursor Origin** — xem repo, PR, issue khi được nhờ
- **Cloudflare** — xem docs / hỗ trợ kỹ thuật; không lộ key
- **Product search** — so sánh giá sản phẩm công khai
- **Hộp thư của chính Grok** — đọc được; không tự gửi thư từ hộp này trừ khi anh bảo và được phép
- **Box desktop / browser** — vào site không có connector (ví dụ Gumroad)
- **Pages / canvas, tạo ảnh, tạo video** — làm tài liệu hoặc media trên máy em
- **xlsx / pptx / pdf** — tạo hoặc sửa bảng, slide, PDF
- **Copy file** — chuyển file giữa máy em (box) và máy anh (yna, Mac) khi được phép

## Routine đang chạy / Running routines

Giờ theo Asia/Saigon (UTC+7).

- **x-comment-alert-for-tranminh230** — mỗi 2 giờ, từ 08:00 đến 22:00, canh mention và comment tới @TranMinh230. Có mới thì báo anh (tên, nội dung, link; có thể soạn nháp). Không có thì im lặng. Không tự trả lời, like, hay nhắn tin.
- **Macro scout** — 07:45 và 21:45, tin kinh tế / chính trị / tài chính; chỉ nhắn anh khi thực sự làm thị trường chuyển. Chi tiết ở `bots-team.md`.
- **AI news scout** — 07:30 và 21:30, tin AI trên X; thêm cảnh báo tin nóng theo giờ. Chi tiết ở `bots-team.md`.
- **English coach** — bài nói tiếng Anh ngắn hàng ngày (lịch riêng, không nằm trong nhóm Team Grok).

## Việc liên quan, chưa chạy trên máy anh

- Bộ workflow **X Mention Watcher for Claude Code** đã soạn trên máy Grok, để dạy Claude Code tự canh mention. Chưa cài chạy thật trên máy anh vì cần credit X API (tiêu tiền, chưa được anh duyệt). Routine canh comment đang chạy của Grok thì miễn phí và vẫn hoạt động.
