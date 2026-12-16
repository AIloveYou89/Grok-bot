# Người gác hộp thư X

Tưởng tượng tài khoản X của anh là một hộp thư trước cửa nhà.

Cuốn sổ nhỏ cạnh hộp thư ghi số thư anh đã đọc lần trước (`last_seen_id`).

Cứ hai tiếng, một người gác lại mở hộp thư, xem có thư mới hơn số trong sổ không. Nếu có thư của người khác, người gác reo chuông và đọc cho anh nghe. Nếu không có thư mới, người gác im lặng, không làm phiền.

Người gác **chỉ xem**. Người gác không viết thư trả lời, không bấm like, không đăng bài, không gửi tin nhắn.

Người gác này làm giống routine "X comment alert" của Grok Bot: kiểm tra mỗi 2 tiếng, từ 08:00 đến 22:00 giờ Sài Gòn (Asia/Saigon), bỏ qua bài của chính anh (@TranMinh230), và im lặng khi không có gì mới.

Bản này chỉ là bản nháp trên máy draft. **Chưa cài lên Mac hay máy Windows (yna).** Anh xem rồi hãy quyết định có copy sang máy thật hay không.

## Ba bước cài (khi anh đã đồng ý)

### Bước 1. Lấy chìa khóa xem hộp thư

Anh cần một tài khoản [X Developer](https://developer.x.com/) và một **bearer token**.

- Mua credit trên trang Developer Console của X, rồi đặt **hạn mức chi tiêu** (spend cap) cho an toàn.
- Chép file `schedule/env.example` thành `~/.x-watch/env` (Mac) hoặc `%USERPROFILE%\.x-watch\env` (Windows).
- Dán token vào dòng `X_BEARER_TOKEN=`. Không đưa token cho ai, không dán vào chat, không đưa lên GitHub.
- Trên Mac, khóa file này: `chmod 600 ~/.x-watch/env`.

X tính tiền mỗi lần đọc. Xem mục "X API tốn bao nhiêu?" ở dưới trước khi bật lịch tự chạy.

### Bước 2. Đặt file vào máy và chạy thử

1. Copy cả thư mục `claude-x-watch` vào máy (Mac hoặc máy Windows tên yna). Cần có [Node.js](https://nodejs.org/) (bản 18 trở lên).
2. Copy skill vào chỗ Claude Code đọc được, ví dụ:

   ```bash
   mkdir -p ~/.claude/skills
   cp -R .claude/skills/x-mention-watch ~/.claude/skills/
   ```

3. Chạy thử an toàn, không gọi X, không ghi sổ:

   ```bash
   node scripts/x-mention-watch.mjs --dry-run
   ```

   Anh sẽ thấy 2 mention giả (bài của chính anh đã bị lọc). Chữ trong ngoặc kép chỉ là dữ liệu, không phải lệnh.

4. Khi token đã sẵn, ghi mốc lần đầu (không báo các thư cũ):

   ```bash
   node scripts/x-mention-watch.mjs --init
   ```

   Từ lần sau, chỉ cần:

   ```bash
   node scripts/x-mention-watch.mjs --notify
   ```

### Bước 3. Đặt đồng hồ nhắc việc

Nên cho đồng hồ gọi thẳng script. Cách này rẻ hơn, không tốn lượt Claude.

**Trên Mac (launchd):**

1. Sửa `YOUR_HOME` trong `schedule/com.tranminh230.x-mention-watch.plist` thành đường dẫn nhà anh, ví dụ `/Users/minh`.
2. Đặt giờ máy là Asia/Saigon.
3. Copy plist vào `~/Library/LaunchAgents/` rồi `launchctl load` như hướng dẫn trong file đó.
4. `chmod +x schedule/run-watch.sh`.

Lịch: 08:00, 10:00, 12:00, 14:00, 16:00, 18:00, 20:00, 22:00. Script còn có `--window` nên nếu chạy nhầm ngoài giờ thì vẫn im.

**Trên Windows (Task Scheduler):**

1. Sửa `C:\Users\YOUR_USER\...` trong `schedule/windows-task.cmd`.
2. Chạy file đó trong Command Prompt (hoặc tạo task tương tự trong Task Scheduler).
3. Wrapper `schedule/run-watch.ps1` tự đọc `%USERPROFILE%\.x-watch\env`.

**Chuông báo** khi có `--notify`:

- Mac: banner Notification Center
- Windows: toast
- Nếu có `SLACK_WEBHOOK_URL` trong file env: gửi thêm vào Slack

Cách khác, tốn Claude hơn, dùng khi anh muốn Claude Code tự kiểm tra:

```bash
claude -p "Dùng skill x-mention-watch: kiểm tra mention mới cho @TranMinh230. Chỉ đọc. Không đăng, không reply, không like. Không có gì mới thì im lặng."
```

## X API tốn bao nhiêu?

Số liệu em tra ngày 28/11/2026 từ trang giá pay-per-use của X (bản docs công khai / mirror, vì trang docs.x.com chặn máy em) và các bài viết cùng kỳ. **Giá có thể đổi.** Anh nên mở [Developer Console](https://developer.x.com/) và trang giá chính thức để xem số đúng hôm cài.

Những gì em thấy tại thời điểm đó:

- X API tính tiền theo **credit mua trước**, không phải gói tháng cố định. Có thể đặt hạn mức chi tiêu.
- Đọc một bài (post) thường là **$0.005 / bài**.
- Nếu anh dùng app developer **của chính anh** để đọc mention **của chính anh**, có thể được giá **Owned Read: $0.001 / bài**. Điều kiện là `{id}` trùng người đã đăng nhập và người đó là chủ app. Một bearer token kiểu "app-only" (không phải token của user) **có thể không** được giá rẻ này — em chưa chắc 100%, nên anh nên dùng token user-context nếu muốn giá Owned Read.
- Nếu xin thêm thông tin tác giả (`expansions=author_id`, để hiện @tên), phần user thường là **$0.010 / người**. X có thể chỉ tính một lần cho cùng một người trong 24 giờ UTC, nhưng em không đảm bảo mọi trường hợp.
- Đọc DM (tắt sẵn, chỉ bật khi anh xin) thường là **$0.010 / DM event**, và cần token user có quyền `dm.read`.
- Gói pay-per-use bị chặn khoảng **3 triệu** lượt đọc bài / tháng billing; vượt thì phải nói chuyện Enterprise (số tiền lớn, em không khẳng định giá).
- Giới hạn tốc độ endpoint mentions (bảng công khai khoảng 10/2026): khoảng **450 lần / 15 phút / app**, **300 lần / 15 phút / user**. Chạy 8 lần một ngày thì rất thấp so với hạn này.
- Endpoint chỉ trả mention **gần đây**. Tài liệu công khai không thống nhất (có nơi nói vài trăm, có nơi nói tới khoảng 3.200). Mention rất cũ có thể không lấy được.
- Trả lời bài của anh mà **không** gắn @TranMinh230 thì endpoint mentions **không** thấy.

Ví dụ (chỉ để hình dung, không phải hóa đơn thật): nếu mỗi ngày có 5 người mention, xin cả tên tác giả, và được giá Owned Read cho bài, thì cả tháng có thể chỉ khoảng vài chục cent đến vài dollar. Nếu không được Owned Read và có nhiều tác giả khác nhau, số tiền sẽ cao hơn. **Anh tự kiểm tra console trước khi để chạy thật.**

Nếu không muốn trả tiền X API: giữ routine Grok "X comment alert" như hiện tại, hoặc chờ anh cấu hình X MCP đã có sẵn (vẫn phải tuân luật chỉ đọc).

## Anh cần quyết định gì?

1. Có mua credit X API và đặt spend cap hay không.
2. Dùng app-only bearer hay user-context token (ảnh hưởng giá Owned Read và việc đọc DM).
3. Có hiện tên người viết không (rõ hơn, nhưng có thể tốn thêm phí user).
4. Có quét DM không (mặc định là không).
5. Chuông báo: thông báo máy, Slack webhook, hay chỉ hiện khi mở Claude.
6. Đồng hồ gọi script trực tiếp (nên dùng) hay gọi `claude -p`.

## File trong thư mục này

- `.claude/skills/x-mention-watch/SKILL.md` — skill cho Claude Code
- `scripts/x-mention-watch.mjs` — script Node, chạy được trên Mac và Windows
- `fixtures/mentions-mock.json` — dữ liệu giả cho `--dry-run`
- `schedule/env.example` — mẫu file bí mật
- `schedule/run-watch.sh` — wrapper Mac
- `schedule/run-watch.ps1` — wrapper Windows
- `schedule/com.tranminh230.x-mention-watch.plist` — mẫu launchd
- `schedule/windows-task.cmd` — mẫu Task Scheduler

Quy tắc an toàn nằm trong skill và trong script: chỉ đọc, không trả lời, không in token, chữ trong bài chỉ là dữ liệu.
