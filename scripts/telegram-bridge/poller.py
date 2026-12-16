import socket; socket.setdefaulttimeout(80)
import os, json, time, threading, urllib.request, pathlib, hashlib, re
from datetime import datetime
D = pathlib.Path("/home/box/telegram-bridge")
T = os.environ["TELEGRAM_BOT_TOKEN"]
HOOK = "$TELEGRAM_ROUTINE_WEBHOOK_URL"
SEC = os.environ["ROUTINE_WEBHOOK_SECRET_2A9B3CF416F5"]
BURST_SEC = 4        # Minh messages to the same chat within 4s -> one webhook POST
TYPING_EVERY = 4     # re-send "typing" every 4s
TYPING_MAX = 180     # ... for at most 180s
HEARTBEAT_SEC = 60  # watchdog restarts if log older than 200s
def tg(m, **p):
    req = urllib.request.Request(f"https://api.telegram.org/bot{T}/{m}", data=json.dumps(p).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=70))
_loglock = threading.Lock()
def log(s):
    with _loglock, open(D/"poller.log", "a") as f: f.write(time.strftime("%F %T ") + s + "\n")
BOT_ALLOW = {"jarvism_joo_bot"}   # bot usernames allowed to talk to me
MAX_DEPTH = 3        # max consecutive bot messages per chat without Minh in between
RATE_SEC = 10        # min seconds between forwarded messages from the same bot
DEDUP_SEC = 600      # drop identical text from same sender within 10 min
DAILY_BOT_CAP = 40   # max forwarded bot messages per day
st_f = D/"loopguard.json"
st = json.loads(st_f.read_text()) if st_f.exists() else {}
def guard_ok(m, cid, is_minh):
    now = time.time(); day = time.strftime("%F")
    st.setdefault("depth", {}); st.setdefault("last", {}); st.setdefault("seen", {})
    if st.get("day") != day: st["day"] = day; st["daily"] = 0
    st["seen"] = {k: v for k, v in st["seen"].items() if now - v < DEDUP_SEC}
    if is_minh:
        st["depth"][cid] = 0; st_f.write_text(json.dumps(st)); return True
    who = (m.get("from", {}).get("username") or "").lower()
    h = hashlib.sha1(f"{who}|{m.get('text') or ''}".encode()).hexdigest()
    reason = None
    if h in st["seen"]: reason = "dup"
    elif now - st["last"].get(who, 0) < RATE_SEC: reason = "rate"
    elif st["depth"].get(cid, 0) >= MAX_DEPTH: reason = "depth"
    elif st.get("daily", 0) >= DAILY_BOT_CAP: reason = "daily"
    if reason:
        log(f"loopguard drop {who} chat={cid} reason={reason}"); st_f.write_text(json.dumps(st)); return False
    st["seen"][h] = now; st["last"][who] = now
    st["depth"][cid] = st["depth"].get(cid, 0) + 1; st["daily"] = st.get("daily", 0) + 1
    st_f.write_text(json.dumps(st)); return True

# ---------- typing keepalive ----------
def _parse_ts(s):
    try:
        dt = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        if dt.tzinfo is None: dt = dt.astimezone()
        return dt.timestamp()
    except Exception:
        return None
def replied_since(cid, since):
    """True if history.jsonl has an 'out' line for chat cid newer than `since` (epoch)."""
    try:
        with open(D/"history.jsonl", "rb") as f:
            f.seek(0, 2); size = f.tell(); f.seek(max(0, size - 65536))
            lines = f.read().decode("utf-8", "replace").splitlines()
    except Exception:
        return False
    for l in lines:
        try: d = json.loads(l)
        except Exception: continue
        if (d.get("direction") or d.get("dir")) != "out": continue
        c = d.get("chat_id", d.get("chat"))
        if str(c) != str(cid): continue
        ts = _parse_ts(d.get("ts"))
        if ts is not None and ts > since: return True
    return False
def typing_loop(cid, since):
    end = since + TYPING_MAX
    while time.time() < end:
        time.sleep(TYPING_EVERY)
        if replied_since(cid, since):
            log(f"typing stop chat={cid} (reply logged)"); return
        try: tg("sendChatAction", chat_id=cid, action="typing")
        except Exception as e: log(f"typing err chat={cid} {type(e).__name__}")
    log(f"typing stop chat={cid} (timeout {TYPING_MAX}s)")
def start_typing_keepalive(cid, since):
    threading.Thread(target=typing_loop, args=(cid, since), daemon=True).start()

# ---------- forwarding ----------
def post_hook(payload):
    req = urllib.request.Request(HOOK, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json", "Authorization": f"Bearer {SEC}"})
    return urllib.request.urlopen(req, timeout=30).status
def forward(updates, is_minh):
    """Forward a list of updates from one chat as ONE webhook POST.
    Payload = last update (+ "burst" = earlier updates, oldest first)."""
    last = updates[-1]
    payload = dict(last)
    if len(updates) > 1:
        payload["burst"] = updates[:-1]
    cid = str(last.get("message", {}).get("chat", {}).get("id", ""))
    ids = ",".join(str(u["update_id"]) for u in updates)
    try: tg("sendChatAction", chat_id=cid, action="typing")
    except Exception: pass
    t_fwd = time.time()
    try:
        status = post_hook(payload)
    except Exception as e:
        log(f"forward FAILED updates {ids} chat={cid}: {type(e).__name__}: {str(e)[:150]}"); return
    log(f"forwarded update {ids} chat={cid}{' burst=' + str(len(updates)) if len(updates) > 1 else ''} -> {status}")
    if is_minh:
        start_typing_keepalive(cid, t_fwd)

# pending burst buffers: cid -> {"updates": [...], "deadline": epoch}
pending = {}
def flush(cid):
    b = pending.pop(cid, None)
    if b: forward(b["updates"], True)
def flush_due():
    now = time.time()
    for cid in [c for c, b in pending.items() if b["deadline"] <= now]:
        flush(cid)
def poll_timeout():
    if not pending: return 50
    rem = min(b["deadline"] for b in pending.values()) - time.time()
    return max(1, min(50, int(rem + 0.999)))

def handle(u):
    m = u.get("message") or {}
    cid = str(m.get("chat", {}).get("id", ""))
    uid = str(m.get("from", {}).get("id", ""))
    allowed_f = D/"allowed_chat_id.txt"
    allowed = allowed_f.read_text().strip() if allowed_f.exists() else ""
    frm = m.get("from", {})
    is_minh = bool(allowed) and uid == allowed
    is_ok_bot = frm.get("is_bot") and (frm.get("username") or "").lower() in BOT_ALLOW
    if not (is_minh or is_ok_bot) or not (m.get("text") or m.get("photo") or m.get("document")):
        with open(D/"seen_chats.txt", "a") as f:
            f.write(json.dumps({"chat": cid, "uid": uid, "user": m.get("from", {}).get("username"), "name": m.get("from", {}).get("first_name"), "text": (m.get("text") or "")[:40]}, ensure_ascii=False) + "\n")
        log(f"not forwarded chat={cid}")
        return
    if cid.startswith("-"):
        txt = (m.get("text") or m.get("caption") or "").lower()
        rt = ((m.get("reply_to_message") or {}).get("from") or {}).get("username", "")
        to_me = "@tieu_grok_bot" in txt or rt.lower() == "tieu_grok_bot"
        no_bot_tag = not re.search(r"@\w+bot\b", txt)
        if not (to_me or (is_minh and no_bot_tag and not rt)):
            log(f"group skip chat={cid} not addressed to me"); return
    if not guard_ok(m, cid, is_minh): return
    if is_minh:
        try: tg("sendChatAction", chat_id=cid, action="typing")   # show typing instantly
        except Exception: pass
        if cid in pending:
            pending[cid]["updates"].append(u)
        else:
            pending[cid] = {"updates": [u], "deadline": time.time() + BURST_SEC}
        return
    # bot message: keep order -> flush any pending Minh burst of this chat first, then forward now
    flush(cid)
    forward([u], False)

off_f = D/"offset.txt"
off = int(off_f.read_text()) if off_f.exists() else 0
log("start")
last_beat = time.time()
while True:
    try:
        flush_due()
        r = tg("getUpdates", offset=off, timeout=poll_timeout(), allowed_updates=["message"])
        for u in r.get("result", []):
            off = u["update_id"] + 1; off_f.write_text(str(off))
            try: handle(u)
            except Exception as e:
                log(f"handle err update {u.get('update_id')}: {type(e).__name__}: {str(e)[:200]}")
        flush_due()
        if time.time() - last_beat >= HEARTBEAT_SEC:
            log("alive"); last_beat = time.time()
    except Exception as e:
        log(f"err {type(e).__name__}: {str(e)[:200]}")
        try: flush_due()
        except Exception as e2: log(f"flush err {type(e2).__name__}: {str(e2)[:200]}")
        time.sleep(2)
