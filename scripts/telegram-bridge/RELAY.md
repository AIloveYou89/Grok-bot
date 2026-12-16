# Cloudflare relay (tieu-grok-relay) — STATUS: LIVE (cut over 2026-12-09 ~21:08 +07)

- Worker: tieu-grok-relay, <RELAY_WORKER_URL> (free tier, workers.dev)
- KV namespace: tieu-grok-relay (id <KV_NAMESPACE_ID>), binding `KV` (dedupe by update_id, loop guard)
- Source: relay/worker.js (deployed via relay/deploy-nosecrets.js through the Cloudflare MCP `execute` tool)
- Required Worker secrets (NOT yet set — the connector refuses to pass secrets from box files):
  TELEGRAM_BOT_TOKEN, ROUTINE_WEBHOOK_SECRET (= $ROUTINE_WEBHOOK_SECRET_2A9B3CF416F5), WEBHOOK_SECRET (random, any A-Za-z0-9_- string)
  Set in dashboard: Workers & Pages > tieu-grok-relay > Settings > Variables and secrets,
  or `npx wrangler secret put <NAME> --name tieu-grok-relay`.
  Until WEBHOOK_SECRET exists the Worker answers 403 to every POST (fails closed).
- Logic: header X-Telegram-Bot-Api-Secret-Token check; only Minh (<MINH_TELEGRAM_USER_ID>) or is_bot Jarvism_joo_bot;
  groups only if "@Tieu_Grok_bot" in text/caption or reply to Tieu_Grok_bot; Minh's accepted messages get
  typing + 👍 reaction instantly, then the full Update is POSTed to the routine webhook (Bearer secret);
  JarvisW: max 3 consecutive bot turns/chat until Minh speaks, 10s min gap, text dedupe 10 min, 40/day cap.
  No burst coalescing (each message = one forward); no 4s typing keepalive (one typing action on receipt).

## Cutover (after secrets are set)
    RELAY_WEBHOOK_SECRET=<same as WEBHOOK_SECRET> ./cutover.sh   # stops poller+watchdog, setWebhook, prints getWebhookInfo

## Rollback
    ./rollback.sh   # deleteWebhook, restart poller.py + watchdog.sh with nohup
(Files are never deleted; poller.py/watchdog.sh untouched.)

## send.py
    python3 send.py --chat <id> [--reply-to <msg_id>] [--chat-type group|private] [--chat-title T] [--dry-run] < text

## Update 2026-12-09 (live)
- Secrets on the Worker: TELEGRAM_BOT_TOKEN, RELAY_SECRET (used both as Telegram secret_token and as HMAC key). Old WEBHOOK_SECRET / ROUTINE_WEBHOOK_SECRET are no longer used.
- Forward header: X-Relay-Signature: t=<unix>,v1=hex(HMAC-SHA256(RELAY_SECRET, t + "." + raw_body)); no Authorization header.
- Backup of the previous worker: relay/worker.js.bak-*. Poller + watchdog stopped (files kept). Rollback: ./rollback.sh (note: poller.py still forwards with the dead Bearer secret, so rollback alone will not reach the routine).

## Update 2026-12-09 23:15 (+07): bot messages need an explicit @mention
- Change in relay/worker.js (group/supergroup branch): messages from bots (`m.from.is_bot`, i.e. JarvisW) are forwarded ONLY if text/caption contains "@Tieu_Grok_bot" (case-insensitive). A reply to Tieu_Grok_bot alone is no longer enough, so JarvisW's pure acks ("✅ JarvisW đã nhận tin...") no longer wake the routine. Dropped bot messages get no reaction and no forward (the check runs before the KV update_id dedupe and loop guard).
- Minh's messages: unchanged (mention OR reply still forwarded, with typing + 👍). Secret check, HMAC signing, loop guard, update_id dedupe unchanged.
- Backups: relay/worker.js.bak-20261209231522, relay/deploy-nosecrets.js.bak-20261209231522 (the deploy script embeds the source, so it was re-synced).
- Deployed via deploy-nosecrets.js (Cloudflare MCP execute) -> version 4 (<version-id>, 2026-12-09 23:15 +07). Deployed source sha256 == local worker.js; secrets RELAY_SECRET + TELEGRAM_BOT_TOKEN and KV binding kept. Unsigned POST -> 403. Telegram webhook registration untouched; no Telegram messages sent.
