#!/bin/bash
# Cutover poller -> Worker webhook. Run ONLY after the 3 Worker secrets are set (see RELAY.md).
# Needs env: TELEGRAM_BOT_TOKEN, RELAY_WEBHOOK_SECRET (same value as Worker secret WEBHOOK_SECRET).
set -e
cd /home/box/telegram-bridge
URL=${RELAY_WORKER_URL:?set RELAY_WORKER_URL}
kill "$(cat poller.pid)" "$(cat watchdog.pid)" 2>/dev/null || true
curl -s "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/setWebhook" \
  --data-urlencode "url=$URL" --data-urlencode "secret_token=$RELAY_WEBHOOK_SECRET" \
  --data-urlencode 'allowed_updates=["message"]' --data-urlencode drop_pending_updates=false | python3 -c 'import sys,json;print(json.load(sys.stdin).get("ok"))'
curl -s "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/getWebhookInfo" | python3 -c 'import sys,json;r=json.load(sys.stdin)["result"];print({k:r.get(k) for k in("url","pending_update_count","last_error_message","allowed_updates")})'
