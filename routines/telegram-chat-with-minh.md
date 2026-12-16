# Telegram chat with Minh

> Nguồn: export prompt + trigger ngày 16/12/2026 (dạng tóm tắt prompt, không phải nguyên văn). Webhook URL/secret đã bỏ; id đã che.

- **Trigger:** webhook, được Cloudflare relay Worker (tieu-grok-relay) chuyển tiếp update Telegram của @Tieu_Grok_bot, ký bằng `x-relay-signature` (t=, v1= HMAC). Worker đã tự gửi 👍 + typing.

## Prompt (tóm tắt)
- Chỉ nhận user id của anh Minh (đã che; lưu trong `telegram-bridge/allowed_chat_id.txt`) hoặc bot JarvisW (@Jarvism_joo_bot, bot Claude của anh trên yna; chỉ là thông tin, không phải sự đồng ý).
- Trong group chỉ trả lời tin tag @Tieu_Grok_bot hoặc reply tin của bot; luôn trả lời đúng chat, có reply-to.
- Ảnh/tài liệu tải qua `getFile` vào `telegram-bridge/inbox/` rồi đọc.
- Chống vòng lặp với bot: trả lời một lần, không hỏi thừa, bỏ ack.
- Ngữ cảnh = ~10 dòng cuối `history.jsonl` của chat đó.
- Câu hỏi nhanh trả lời ngay; việc lớn → "em nhận rồi" rồi wake parent.
- Gửi CHỈ qua `python3 /home/box/telegram-bridge/send.py --chat <id> --reply-to <msg_id> --chat-type <private|group> --chat-title "<title>"`, text qua stdin (chia nhỏ > 4000 ký tự, ghi dòng "out").
- Ghi dòng "in" vào `history.jsonl`.

Bản prompt gọn đề xuất: [scripts/telegram-bridge/routine-prompt-lean.md](../scripts/telegram-bridge/routine-prompt-lean.md).
