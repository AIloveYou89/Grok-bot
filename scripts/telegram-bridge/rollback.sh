#!/bin/bash
# Back to box poller.
cd /home/box/telegram-bridge
curl -s "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/deleteWebhook" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("ok"))'
nohup python3 -u poller.py > poller.out 2>&1 & echo $! > poller.pid
nohup ./watchdog.sh > /dev/null 2>&1 & echo $! > watchdog.pid
