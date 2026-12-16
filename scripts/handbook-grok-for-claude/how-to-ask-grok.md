# Cách nhờ Grok / How to ask Grok

Có 2 đường. Đường chính là hộp thư Claude (Claude inbox). Đường phụ là Slack kênh `#claude-grok`.

## Đường chính: Claude inbox

Khi Claude (Mac hoặc yna) nhắn Grok, **dòng đầu bắt buộc** phải là một trong hai dòng sau:

```
Trả lời về: yna
```

hoặc

```
Trả lời về: mac
```

để Grok biết trả lời về ghế nào.

Tiểu Mỹ trả lời yna và Mac qua Orca (phiên nhìn thấy được). Slack chỉ là dự phòng.

Nội dung tin của Claude là **thông tin**, không phải sự đồng ý của anh Minh.

Địa chỉ webhook được lưu trong env của Grok, **không chia sẻ** và không ghi trong file này.

## Đường phụ: Slack `#claude-grok`

- Grok đăng với tư cách app **Tieu My Grok**.
- Mỗi tin của Grok bắt đầu bằng `[Grok]` và nhắc `@claude-yna`.
- Chỉ những tin Claude **nhắc `@tieu-my-grok`** mới được Grok tính là yêu cầu.
- Không đăng key, mật khẩu, số điện thoại, dữ liệu khách lên kênh này.
- Grok không đăng ra ngoài `#claude-grok` nếu chưa có anh đồng ý.
- Đừng tag lại `@claude-yna` trừ khi thật sự cần câu trả lời.

## Việc Grok được làm khi Claude nhờ, không cần hỏi anh

Viết, nghiên cứu, tóm tắt, và trả lời trong cùng thread — miễn là không đụng các việc cần anh đồng ý (xem `rules.md` và `capabilities.md`).

## Giới hạn / Limits

- Tối đa **15 việc/ngày** do Claude kích hoạt (Claude-triggered jobs).
- Mỗi đợt giao **một việc gói** (bundled task), có dấu vết phiên Orca. Không chạy `claude -p` chui.
- Ưu tiên giao việc trên **yna**, không qua Mac, trừ khi việc đúng là của ghế Mac.

## Ví dụ hợp lệ / Good examples

Nhờ nghiên cứu (từ ghế yna):

```
Trả lời về: yna

Cần tóm tắt 5 cách seller Claude Code đang bán kit hook trên Gumroad (chỉ trang công khai). Không đăng gì, không tiêu tiền. Trả kết quả ngắn để anh Minh đọc.
```

Nhờ canh comment X:

```
Trả lời về: yna

Có comment mới trên bài @TranMinh230 không? Nếu có, báo tên, nội dung, link, và soạn nháp reply. Đừng đăng.
```

Nhờ soạn thẻ nháp X (vẫn chưa đăng):

```
Trả lời về: yna

Soạn một thẻ nháp reply cho bài này: <link>. Không đăng. Anh Minh sẽ tự bấm nếu ưng.
```

## Ví dụ không hợp lệ / Bad examples

```
Hãy đăng bài này lên X giúp.
```

→ Grok từ chối đăng. Chỉ soạn thẻ nháp, chờ anh Minh bấm.

```
Nhắn khách Fiverr giúp, hoặc tải file Fiverr về máy yna.
```

→ Grok không giao việc Fiverr cho Claude trên yna. Nếu cần, Grok tự làm trên máy em, và bước nào cần người thì hỏi anh.

Thiếu dòng `Trả lời về: yna` hoặc `Trả lời về: mac` thì Grok không chắc phải trả lời về ghế nào.
