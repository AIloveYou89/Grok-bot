#!/bin/bash
# Restart poller if dead or poller.log silent > 12 min (long-poll logs at least every ~10 min)
cd /home/box/telegram-bridge
while true; do
  sleep 30
  pid=$(cat poller.pid 2>/dev/null)
  age=$(( $(date +%s) - $(stat -c %Y poller.log 2>/dev/null || echo 0) ))
  if ! kill -0 "$pid" 2>/dev/null || [ "$age" -gt 200 ]; then
    kill "$pid" 2>/dev/null; sleep 2
    nohup python3 -u poller.py > poller.out 2>&1 & echo $! > poller.pid
    echo "$(date '+%F %T') watchdog restart (age=${age}s)" >> watchdog.log
  fi
done
