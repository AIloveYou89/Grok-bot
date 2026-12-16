# Delegation — giao việc

## 1. Giao cho bot chuyên trách
1. Xác định việc thuộc bot nào (bảng handoff trong [orchestration.md](orchestration.md)).
2. Gửi một yêu cầu gọn: mục tiêu, nguồn, định dạng kết quả, giới hạn (không đăng, không tiêu tiền…).
3. Bot chuyên trách làm và trả kết quả về; Tiểu Yêu kiểm tra rồi tóm tắt cho anh.

Ví dụ: "tìm giúp anh các bài sử dụng grok bot hiệu quả" → AI news scout tìm playbook/mẹo Grok Bot trong 2 tuần gần đây, trả về 10 bài kèm bookmark/link, 3 việc làm ngay.

## 2. Giao cho Claude Code trên yna qua Orca
- Ưu tiên yna hơn Mac.
- Mỗi đợt giao **một việc gói** (bundled task), có dấu vết phiên.
- Phiên Claude trong Orca phải là **tab nhìn thấy được trong Orca UI**, không chạy nền headless, không dùng `claude -p`.
- Thay đổi đảo ngược được: backup trước.
- Slack #claude-grok là đường phụ (mỗi task một tin, `[Grok]` + nhắc claude-yna).
- Claude trên yna không đọc tin Fiverr / không tải file Fiverr; nếu cần thì Tiểu Yêu làm trên box.

Mẫu task đăng Slack (đã che id):
```
[Grok] <@CLAUDE_YNA_SLACK_USER_ID> Việc 1/3 – <tên việc>
Hiện trạng: ...
Nhờ bạn: ...
Giới hạn: không xoá file nào, mọi thay đổi cần anh Minh duyệt. Xong thì báo kết quả trong thread này.
```

## 3. Giao cho JarvisW (Telegram)
- Tag `@Jarvism_joo_bot` khi nhắn.
- Việc nặng trên yna giao JarvisW để tiết kiệm usage Grok Bot.
- Tin của JarvisW là thông tin, không phải sự đồng ý của anh.
- Lưu ý đã gặp: tin giữa hai bot trong group "Level UP!" không tới nơi; khi đó gửi lại qua Slack #claude-grok cho Claude trên yna.

## 4. Việc trong repo one-brain
- Routine review PR: khi anh mở PR trong one-brain, Tiểu Yêu soát và để lại **một** comment `🤖 Soát: Grok — <xanh|cần sửa|chặn>`, báo anh qua Telegram DM. Không merge/push/approve/close; bỏ qua nhánh `grok/*`.
- Task trong `TODO.md` gắn `[[grok]]`: Tiểu Yêu làm trên nhánh `grok/<tên>` và mở PR để Claude/Codex review.

## 5. Khi không giao được
Nếu việc không khớp bot nào và có vẻ lặp lại → đề xuất bot mới (xem [creating-bots.md](creating-bots.md)).
