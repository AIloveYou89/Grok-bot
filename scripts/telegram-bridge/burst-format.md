# Burst field in the routine webhook payload (poller.py, from 2026-12-09 17:13)

The poller waits up to **4 s** (fixed window from the first message) for more messages from
**Minh** in the **same chat**, then sends **one** webhook POST for all of them → one routine run.

## Payload shape
The body is still the Telegram `Update` of the **last** message in the burst, unchanged,
plus one optional top-level field:

```json
{
  "update_id": 123,
  "message": { "message_id": 52, "chat": {...}, "from": {...}, "text": "third msg" },
  "burst": [
    { "update_id": 121, "message": { "message_id": 50, "text": "first msg", ... } },
    { "update_id": 122, "message": { "message_id": 51, "text": "second msg", ... } }
  ]
}
```

- `burst` is **absent** when there is only one message (payload identical to before).
- `burst` = the **earlier** updates, oldest first. It does NOT include the top-level (last) update.
- Full chronological order = `burst` + [top-level update].
- Reply to the **last** message: `reply_to_message_id = message.message_id` (the top-level one).
- Read text from `message.text`, or `message.caption` for photos/documents; photos are in `message.photo`.
- Only Minh's messages are coalesced. Messages from bots (JarvisW) are forwarded immediately and
  alone; if a bot message arrives while a Minh burst is pending in the same chat, the Minh burst
  is flushed first, so order is kept.
- Messages that the poller would skip anyway (not addressed to @Tieu_Grok_bot in a group, strangers,
  loopguard drops) never enter a burst.

## Routine side
If `burst` exists: treat all messages in order as one turn from Minh and answer them together
in one reply. Log one `in` line per message to history.jsonl (or one combined `in` line listing
all message_ids).
