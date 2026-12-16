// tieu-grok-relay: Telegram webhook -> guard -> Grok Bot routine webhook. Ported from poller.py.
const MINH = "<MINH_TELEGRAM_USER_ID>";
const BOT = "tieu_grok_bot";
const ALLOW_BOTS = new Set(["jarvism_joo_bot"]);
const HOOK = "$TELEGRAM_ROUTINE_WEBHOOK_URL";
const MAX_DEPTH = 3, RATE_SEC = 10, DEDUP_SEC = 600, DAILY_BOT_CAP = 40;

function safeEq(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}
async function sha1(s) {
  const d = await crypto.subtle.digest("SHA-1", new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map(x => x.toString(16).padStart(2, "0")).join("");
}
async function tg(env, method, body) {
  try {
    const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body), signal: AbortSignal.timeout(8000),
    });
    if (!r.ok) console.log("tg", method, r.status);
  } catch (e) { console.log("tg err", method, e.name); }
}
async function hmacHex(key, msg) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", k, new TextEncoder().encode(msg));
  return [...new Uint8Array(sig)].map(x => x.toString(16).padStart(2, "0")).join("");
}
async function forward(env, update) {
  const body = JSON.stringify(update);
  for (let i = 0; i < 2; i++) {
    try {
      const t = Math.floor(Date.now() / 1000);
      const v1 = await hmacHex(env.RELAY_SECRET, `${t}.${body}`);
      const r = await fetch(HOOK, {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Relay-Signature": `t=${t},v1=${v1}` },
        body, signal: AbortSignal.timeout(15000),
      });
      console.log("forwarded", update.update_id, r.status);
      if (r.status < 500) return;
    } catch (e) { console.log("forward err", update.update_id, e.name); }
  }
}
// returns reason string if the bot message must be dropped, else null (and records it)
async function botGuard(env, m, cid) {
  const kv = env.KV, now = Date.now() / 1000;
  const who = (m.from.username || "").toLowerCase();
  const day = new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10);
  const h = await sha1(`${who}|${m.text || ""}`);
  if (await kv.get(`seen:${h}`)) return "dup";
  const last = parseFloat((await kv.get(`last:${who}`)) || "0");
  if (now - last < RATE_SEC) return "rate";
  const depth = parseInt((await kv.get(`depth:${cid}`)) || "0", 10);
  if (depth >= MAX_DEPTH) return "depth";
  const daily = parseInt((await kv.get(`daily:${day}`)) || "0", 10);
  if (daily >= DAILY_BOT_CAP) return "daily";
  await Promise.all([
    kv.put(`seen:${h}`, "1", { expirationTtl: DEDUP_SEC }),
    kv.put(`last:${who}`, String(now), { expirationTtl: 3600 }),
    kv.put(`depth:${cid}`, String(depth + 1), { expirationTtl: 86400 * 3 }),
    kv.put(`daily:${day}`, String(daily + 1), { expirationTtl: 86400 * 2 }),
  ]);
  return null;
}
async function handle(u, env) {
  const m = u.message;
  if (!m || !m.from || !m.chat) return;
  const cid = String(m.chat.id), uid = String(m.from.id);
  const isMinh = uid === MINH;
  const isOkBot = m.from.is_bot === true && ALLOW_BOTS.has((m.from.username || "").toLowerCase());
  if (!(isMinh || isOkBot)) { console.log("ignored sender"); return; }
  if (!(m.text || m.photo || m.document)) { console.log("ignored no content"); return; }
  if (m.chat.type === "group" || m.chat.type === "supergroup") {
    const txt = (m.text || m.caption || "").toLowerCase();
    const rt = (((m.reply_to_message || {}).from || {}).username || "").toLowerCase();
    const mentioned = txt.includes("@" + BOT);
    // Bots (e.g. JarvisW) must explicitly @mention Tieu_Grok_bot; a reply to it is no longer enough (drops pure acks).
    if (m.from.is_bot === true) {
      if (!mentioned) { console.log("bot skip no explicit mention"); return; }
    } else if (!(mentioned || rt === BOT)) { console.log("group skip not addressed"); return; }
  } else if (!isMinh) { console.log("ignored bot in private"); return; }
  // dedupe by update_id
  if (await env.KV.get(`u:${u.update_id}`)) { console.log("dup update", u.update_id); return; }
  await env.KV.put(`u:${u.update_id}`, "1", { expirationTtl: 3600 });
  if (isMinh) {
    const d = await env.KV.get(`depth:${cid}`);
    if (d && d !== "0") await env.KV.put(`depth:${cid}`, "0", { expirationTtl: 86400 * 3 });
    // instant read receipt, in parallel with forwarding
    await Promise.all([
      tg(env, "sendChatAction", { chat_id: m.chat.id, action: "typing" }),
      tg(env, "setMessageReaction", { chat_id: m.chat.id, message_id: m.message_id, reaction: [{ type: "emoji", emoji: "👍" }] }),
      forward(env, u),
    ]);
    return;
  }
  const why = await botGuard(env, m, cid);
  if (why) { console.log("loopguard drop", why, cid); return; }
  await forward(env, u);
}
export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    if (req.method !== "POST") return new Response(url.pathname === "/health" ? "ok" : "tieu-grok-relay");
    if (!env.RELAY_SECRET || !safeEq(req.headers.get("X-Telegram-Bot-Api-Secret-Token") || "", env.RELAY_SECRET || ""))
      return new Response("forbidden", { status: 403 });
    let u;
    try { u = await req.json(); } catch (e) { return new Response("bad request", { status: 400 }); }
    ctx.waitUntil(handle(u, env).catch(e => console.log("handle err", e.name)));
    return new Response("ok");
  },
};
