# Grok review PRs in one-brain

> Nguồn: export prompt + trigger ngày 16/12/2026 (dạng tóm tắt prompt, không phải nguyên văn). Webhook URL/secret đã bỏ; id đã che.

- **Trigger:** GitHub PR opened trong repo private one-brain, do anh Minh mở (16/12 đổi từ opened+pushed để tiết kiệm usage).
- **Gửi kết quả:** không gửi vào chat; comment trên PR + Telegram DM.

## Prompt (tóm tắt)
- Bỏ qua nhánh `grok/*`, PR đã đóng, hoặc head SHA đã review.
- Kiểm tra dòng "Soát:" theo AGENT_PROTOCOL §5, secrets/PII, đường dẫn cấm, tính nhất quán, bug rõ ràng.
- Đăng MỘT comment PR `🤖 Soát: Grok — <xanh|cần sửa|chặn> (commit sha)` với 2–6 gạch đầu dòng.
- Gửi anh Telegram DM ngắn qua Bot API (`$TELEGRAM_BOT_TOKEN`, chat id đã che); ghi vào `telegram-bridge/history.jsonl`.
- Không bao giờ merge/push/approve/close.
