# Messaging — các đường nhắn tin

## 1. Grok Bot chat
Kênh chính giữa anh Minh và Tiểu Yêu. Routine gửi kết quả về đây qua cơ chế "wake parent" (routine chạy xong thì đánh thức phiên chat chính để soạn tin cho anh).

## 2. Telegram (@Tieu_Grok_bot) — [scripts/telegram-bridge/](../scripts/telegram-bridge/)

```mermaid
sequenceDiagram
  participant U as Anh Minh / JarvisW
  participant T as Telegram
  participant W as Cloudflare Worker tieu-grok-relay
  participant R as Routine "Telegram chat with Minh"
  participant S as send.py
  U->>T: tin nhắn
  T->>W: webhook (X-Telegram-Bot-Api-Secret-Token = RELAY_SECRET)
  W->>W: lọc người gửi, group mention, loop guard, dedupe update_id
  W->>T: typing + 👍 (tin của anh Minh)
  W->>R: POST Update, header X-Relay-Signature t=,v1=HMAC-SHA256
  R->>S: trả lời qua stdin
  S->>T: sendMessage (reply_to, chia nhỏ >4000 ký tự)
  S->>S: ghi dòng "out" vào history.jsonl
```

**Lịch sử:** trước 09/12/2026 box chạy `poller.py` (long-poll `getUpdates`) + `watchdog.sh`. Poller gộp các tin liên tiếp của anh Minh trong 4 giây thành một lần gọi ("burst", xem `burst-format.md`) và giữ "typing" tới khi có reply. Từ 09/12/2026 ~21:08 chuyển sang Cloudflare Worker; poller/watchdog dừng nhưng file vẫn giữ. `cutover.sh`/`rollback.sh` để đổi qua lại.

**Luật lọc (worker.js):**
- Chỉ nhận anh Minh (user id lưu trong `allowed_chat_id.txt`, đã che) hoặc bot JarvisW (`jarvism_joo_bot`).
- Trong group/supergroup: tin của anh Minh được chuyển nếu có `@Tieu_Grok_bot` hoặc reply tin của bot; từ 09/12 23:15 tin của bot khác **bắt buộc** tag `@Tieu_Grok_bot` (bỏ ack suông).
- Bot khác nhắn riêng (private) bị bỏ.
- Loop guard cho bot: bỏ tin trùng trong 10 phút, tối thiểu 10 giây giữa 2 tin, tối đa 3 lượt bot liên tiếp khi anh chưa nói, tối đa 40 tin bot/ngày. State lưu trong KV.
- Dedupe theo `update_id` (TTL 1 giờ).
- Thiếu `RELAY_SECRET` thì trả 403 (fail closed).

**Phía routine** (`routine-prompt-lean.md`): xác minh người gửi; tin của JarvisW chỉ là thông tin; đọc ~10 dòng cuối `history.jsonl` của chat đó; ảnh/file tải qua `getFile` vào `telegram-bridge/inbox/`; việc lớn thì trả lời "em nhận rồi" rồi chuyển cho phiên chính; luôn reply đúng tin và đúng chat.

**Gửi:**
```bash
python3 /home/box/telegram-bridge/send.py --chat <chat_id> --reply-to <msg_id> \
  --chat-type <private|group> --chat-title "<title>" < reply.txt
```
Token đọc từ env `$TELEGRAM_BOT_TOKEN`, không bao giờ in ra.

## 3. Slack #claude-grok — [scripts/slack-buttons/](../scripts/slack-buttons/)

- Tiểu Yêu đăng bằng app riêng **"Tieu My Grok"** qua `chat.postMessage` với token `$SLACK_TIEUMY_BOT_TOKEN`, dùng `thread_ts` để trả lời trong thread, nhắc claude-yna bằng `<@CLAUDE_YNA_SLACK_USER_ID>`.
- Đọc thread qua Slack connector nhưng **không đăng qua connector**, vì connector đăng dưới tên anh Minh.
- Mỗi task một tin, bắt đầu bằng `[Grok]`. Chỉ tin của claude-yna có tag bot mới được tính.
- Nút duyệt: `send_approval.py --channel ... --thread-ts ... --request-id ... --text "..."` đăng tin có nút **Duyệt** / **Từ chối**. `listener.py` (Socket Mode, `$SLACK_TIEUMY_APP_TOKEN`) chỉ chấp nhận click từ user id của anh Minh, chống double-click, thay nút bằng dòng trạng thái và ghi `approvals.jsonl`. Log tự che token (`RedactTokensFilter`).
- Các listener Slack đã **tạm dừng từ 04/12/2026** sau khi chuyển sang Claude inbox webhook.

## 4. Claude inbox webhook

- Routine trigger webhook để Claude Code trên Mac hoặc yna nhắn cho Tiểu Yêu.
- Dòng đầu bắt buộc: `Trả lời về: mac` hoặc `Trả lời về: yna`; tuỳ chọn `Phiên: <term_...>` (phiên Orca).
- Trả lời: Mac → `orca terminal send` vào phiên, câu dài gửi dưới dạng đường dẫn file, tiền tố `[Tiểu Mỹ]`; yna → Orca trên yna, dự phòng Slack #claude-grok đăng bằng app riêng.
- Tối đa 15 việc/ngày do Claude kích hoạt. Claude trên yna không bao giờ đọc tin Fiverr hay tải file Fiverr.

## 5. Agent-to-agent (giữa các Grok Bot)

Tiểu Yêu gửi yêu cầu cho bot chuyên trách bằng tin nhắn giữa các agent; bot kia trả lời bất đồng bộ vào chat. Ví dụ 16/12/2026: anh nhờ tìm bài dùng Grok Bot hiệu quả → Tiểu Yêu nhờ AI news scout → scout gửi danh sách kèm link về, Tiểu Yêu tóm tắt lại cho anh.

## 6. brain-change webhook
Script sync trên Mac (`dong_bo_win.sh`) POST vào routine `brain-change-watch` mỗi khi brain chung thay đổi. Payload coi là không tin cậy; chỉ báo thay đổi đáng kể.
