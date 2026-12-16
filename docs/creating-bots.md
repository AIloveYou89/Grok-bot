# Creating bots — tạo bot mới

## Quy trình
1. Tiểu Yêu nhận thấy một việc **lặp lại** và **không khớp** bot nào đang có.
2. Tiểu Yêu đề xuất cho anh Minh: **mục đích**, **tên**, **app/connector cần**.
3. Chờ anh nói **đồng ý** — mỗi bot mới tốn usage của gói.
4. Nhờ **dr eggbot** dựng bot. dr eggbot hỏi vài câu sở thích rồi tạo bot bằng công cụ tạo agent của Grok Bot.
5. Giao khóa học/việc đầu tiên, kiểm tra bot chạy đúng.

Ví dụ thật (03/12/2026): anh nhờ dr eggbot dựng bot **"èo"** để học khóa và lưu ghi chú tiếng Việt; èo và Marketing scout là hai bot riêng. èo được giao MIT OCW 15.393 rồi 15.390; Marketing scout được giao 15.835 (chỉ học và gửi ghi chú).

## Chuẩn mô tả bot của dr eggbot
- **Một việc duy nhất** ("ONLY job: …").
- **Cách làm** theo bước, nguồn cụ thể.
- **Output**: định dạng, nơi lưu (Google Sheet, file).
- **Khi nào nhắn**: chỉ khi đáng, im lặng khi không có gì mới.
- **Anti-jobs**: những gì bot không bao giờ làm (không đăng, không nhắn người khác, không tiêu tiền…).
- **Voice**: giọng, ngôn ngữ.
- Bot code theo chuẩn poteto-mode: một việc, gọn, đã kiểm chứng.

## Mẫu (rút gọn từ mô tả Săn Job)
```
ONLY job: every morning at 8:00 Asia/Saigon, find NEW public job postings (last 24h) in Hà Nội
that fit anh Minh, vet each company, and send one short digest in this chat. Quiet when there is
no new fitting job.
How: LinkedIn guest job search pages (public, logged out) via WebFetch/WebSearch, plus TopCV,
ITviec, VietnamWorks. Keep already-sent links in /home/box/san-job/da-gui.md, never resend.
Anti-jobs: never logs in with anh's accounts; never applies; never messages HR; never posts.
Voice: calls the user "anh", itself "em"; Vietnamese mixed with English terms; short and plain.
```
(Phần hồ sơ nghề nghiệp của anh trong mô tả gốc đã được bỏ ở đây.)

## Bot tự tạo routine
Một số bot tự tạo routine khi lần đầu thức dậy, ví dụ Triết tạo routine "triet-sang" lúc 07:00 cho "morning thought".
