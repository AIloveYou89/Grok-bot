"""Tim video YouTube theo tu khoa + lay transcript. Chi dung thu vien co san cua Python.

Goi thang API noi bo cua YouTube (youtubei) — khong qua trang trung gian (kome.ai...).
YouTube doi API la gay: loi se hien o cot trang_thai, khong im lang.
"""
import html
import json
import re
import time
import urllib.request

API = "https://www.youtube.com/youtubei/v1"
UA = {"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"}
LOC_CHI_VIDEO = "EgIQAQ%3D%3D"  # bo loc "Video" (bo kenh, playlist, shorts ke)


def _post(duong, body):
    req = urllib.request.Request(f"{API}/{duong}?prettyPrint=false",
                                 data=json.dumps(body).encode(), headers=UA)
    return json.load(urllib.request.urlopen(req, timeout=30))


def _duyet(o, khoa):
    if isinstance(o, dict):
        if khoa in o:
            yield o[khoa]
        for v in o.values():
            yield from _duyet(v, khoa)
    elif isinstance(o, list):
        for v in o:
            yield from _duyet(v, khoa)


def _chu(o):
    if not o:
        return ""
    return o.get("simpleText") or "".join(r.get("text", "") for r in o.get("runs", []))


def tim_video(tu_khoa, so_luong=20):
    """Tra ve list dict video theo thu tu YouTube xep hang, toi da so_luong."""
    web = {"clientName": "WEB", "clientVersion": "2.20250101.00.00", "hl": "vi", "gl": "VN"}
    d = _post("search", {"context": {"client": web}, "query": tu_khoa, "params": LOC_CHI_VIDEO})
    ket_qua, da_co = [], set()
    while True:
        for v in _duyet(d, "videoRenderer"):
            if v["videoId"] in da_co:
                continue
            da_co.add(v["videoId"])
            ket_qua.append({
                "video_id": v["videoId"],
                "tieu_de": _chu(v.get("title")),
                "kenh": _chu(v.get("ownerText")),
                "thoi_luong": _chu(v.get("lengthText")),
                "luot_xem": _chu(v.get("viewCountText")),
                "dang_luc": _chu(v.get("publishedTimeText")),
            })
        tiep = next(_duyet(d, "continuationCommand"), None)
        if len(ket_qua) >= so_luong or not tiep:
            return ket_qua[:so_luong]
        time.sleep(1)
        d = _post("search", {"context": {"client": web}, "continuation": tiep["token"]})


TAB_KENH = {"video": "EgZ2aWRlb3PyBgQKAjoA", "shorts": "EgZzaG9ydHPyBgUKA5oBAA%3D%3D"}


def _video_trong_trang(d, ten_kenh):
    """Doc video dai (lockupViewModel) va Shorts (shortsLockupViewModel) trong 1 trang browse."""
    for v in _duyet(d, "lockupViewModel"):
        if v.get("contentType") != "LOCKUP_CONTENT_TYPE_VIDEO":
            continue
        m = v["metadata"]["lockupMetadataViewModel"]
        phan = [p["text"]["content"] for hang in next(_duyet(m, "metadataRows"), [])
                for p in hang.get("metadataParts", []) if "text" in p]
        yield {"video_id": v["contentId"], "tieu_de": m["title"]["content"], "kenh": ten_kenh,
               "thoi_luong": next((b["text"] for b in _duyet(v, "thumbnailBadgeViewModel")), ""),
               "luot_xem": str(_so_like(phan[0])) if phan else "",  # "36 N" -> 36000 (YouTube lam tron)
               "dang_luc": phan[1] if len(phan) > 1 else ""}
    for s in _duyet(d, "shortsLockupViewModel"):
        o = s.get("overlayMetadata", {})
        yield {"video_id": next(_duyet(s, "videoId"), ""), "tieu_de": o.get("primaryText", {}).get("content", ""),
               "kenh": ten_kenh, "thoi_luong": "Shorts",
               "luot_xem": str(_so_like(o.get("secondaryText", {}).get("content", ""))), "dang_luc": ""}


def video_cua_kenh(link_kenh, so_luong=500, tabs=("video", "shorts")):
    """Moi video dai + Shorts cua mot kenh (link hoac @handle). Cung khuon dict voi tim_video.
    Mot trang co nhieu token lat trang (khong chi cua luoi video) ⇒ thu het token trong
    continuationItemRenderer, token da dung thi bo qua."""
    web = {"clientName": "WEB", "clientVersion": "2.20250101.00.00", "hl": "vi", "gl": "VN"}
    if link_kenh.startswith("@"):
        link_kenh = f"https://www.youtube.com/{link_kenh}"
    r = _post("navigation/resolve_url", {"context": {"client": web}, "url": link_kenh.split("?")[0]})
    kenh_id = r["endpoint"]["browseEndpoint"]["browseId"]
    ket_qua, da_co = [], set()
    for tab in tabs:
        trang = [_post("browse", {"context": {"client": web}, "browseId": kenh_id, "params": TAB_KENH[tab]})]
        ten_kenh = next(_duyet(trang[0], "channelMetadataRenderer"), {}).get("title", "")
        token_da_dung = set()
        for d in trang:  # trang moi duoc noi vao cuoi list trong luc duyet
            for v in _video_trong_trang(d, ten_kenh):
                if v["video_id"] and v["video_id"] not in da_co:
                    da_co.add(v["video_id"])
                    ket_qua.append(v)
            if len(ket_qua) >= so_luong:
                return ket_qua[:so_luong]
            for c in _duyet(d, "continuationItemRenderer"):
                tk = next(_duyet(c, "continuationCommand"), {}).get("token")
                if tk and tk not in token_da_dung:
                    token_da_dung.add(tk)
                    time.sleep(1)
                    trang.append(_post("browse", {"context": {"client": web}, "continuation": tk}))
    return ket_qua[:so_luong]


def video_cua_playlist(list_id, so_luong=500):
    """Moi video trong mot playlist (ma sau "list=" hoac ca link). Cung khuon dict voi tim_video."""
    if "list=" in list_id:
        list_id = re.search(r"list=([\w-]+)", list_id).group(1)
    web = {"clientName": "WEB", "clientVersion": "2.20250101.00.00", "hl": "vi", "gl": "VN"}
    trang = [_post("browse", {"context": {"client": web}, "browseId": f"VL{list_id}"})]
    ket_qua, da_co, token_da_dung = [], set(), set()
    for d in trang:
        for v in _duyet(d, "playlistVideoRenderer"):
            if v.get("videoId") and v["videoId"] not in da_co:
                da_co.add(v["videoId"])
                ket_qua.append({"video_id": v["videoId"], "tieu_de": _chu(v.get("title")),
                                "kenh": _chu(v.get("shortBylineText")), "thoi_luong": _chu(v.get("lengthText")),
                                "luot_xem": "", "dang_luc": ""})
        for v in _video_trong_trang(d, ""):
            if v["video_id"] and v["video_id"] not in da_co:
                da_co.add(v["video_id"])
                ket_qua.append(v)
        if len(ket_qua) >= so_luong:
            break
        # 29/10/2026: playlist doi sang continuationItemViewModel, token nam o continuationCommand LONG
        # ben trong (lop ngoai khong co token) => cu lay 100 video dau roi dung im lang.
        for khoa in ("continuationItemRenderer", "continuationItemViewModel"):
            for c in _duyet(d, khoa):
                tk = next((cc["token"] for cc in _duyet(c, "continuationCommand")
                           if isinstance(cc, dict) and cc.get("token")), None)
                if tk and tk not in token_da_dung:
                    token_da_dung.add(tk)
                    time.sleep(1)
                    trang.append(_post("browse", {"context": {"client": web}, "continuation": tk}))
    return ket_qua[:so_luong]


def mot_video(link):
    """Mot video theo link/ma. Lay tieu de + kenh tu player (khong can tim)."""
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", link)
    vid = m.group(1) if m else link
    web = {"clientName": "WEB", "clientVersion": "2.20250101.00.00", "hl": "vi", "gl": "VN"}
    d = _post("player", {"context": {"client": web}, "videoId": vid}).get("videoDetails", {})
    giay = int(d.get("lengthSeconds") or 0)
    return [{"video_id": vid, "tieu_de": d.get("title", ""), "kenh": d.get("author", ""),
             "thoi_luong": f"{giay // 60}:{giay % 60:02d}", "luot_xem": d.get("viewCount", ""), "dang_luc": ""}]


def _chon_phu_de(tracks):
    """Uu tien: tieng Viet chu kenh > tieng Viet tu tao > chu kenh bat ky > tu tao bat ky.
    Hoa diem thi lay tieng Anh: video co long tieng tu dong co nhieu ban tu tao, ban dau co the la
    tieng A Rap dich may (20/10 gap 15/24 video series Claude Design)."""
    def diem(t):
        ma = t.get("languageCode", "")
        return (ma.startswith("vi"), t.get("kind") != "asr", ma.startswith("en"))
    return max(tracks, key=diem)


def lay_transcript(video_id):
    """Tra ve dict: trang_thai, ngon_ngu, loai, noi_dung. Khong nem loi."""
    android = {"clientName": "ANDROID", "clientVersion": "20.10.38", "androidSdkVersion": 30, "hl": "vi"}
    try:
        d = _post("player", {"context": {"client": android}, "videoId": video_id})
        tt = d.get("playabilityStatus", {}).get("status")
        if tt != "OK":
            return {"trang_thai": f"khong_xem_duoc ({tt})"}
        tracks = d.get("captions", {}).get("playerCaptionsTracklistRenderer", {}).get("captionTracks", [])
        if not tracks:
            return {"trang_thai": "khong_co_phu_de"}
        t = _chon_phu_de(tracks)
        req = urllib.request.Request(t["baseUrl"], headers=UA)
        xml = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        doan = re.findall(r"<(?:text|p)\b[^>]*>(.*?)</(?:text|p)>", xml, re.S)
        chu = " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).replace("\n", " ").strip() for s in doan)
        chu = re.sub(r"\s+", " ", chu).strip()
        if not chu:
            return {"trang_thai": "phu_de_rong"}
        return {"trang_thai": "ok", "ngon_ngu": t.get("languageCode", ""),
                "loai": "tu_tao" if t.get("kind") == "asr" else "chu_kenh", "noi_dung": chu}
    except Exception as e:  # mang/YouTube chan: ghi loi vao dong, di tiep video khac
        return {"trang_thai": f"loi ({type(e).__name__})"}


def _so_like(chu):
    """'319 N' -> 319000, '1,2 Tr' -> 1200000, '45' -> 45. Chu viet tat theo hl=vi."""
    m = re.match(r"([\d.,]+)\s*(N|Tr|K|M)?", (chu or "").strip())
    if not m:
        return 0
    so = float(m.group(1).replace(".", "").replace(",", "."))
    return int(so * {"N": 1e3, "K": 1e3, "Tr": 1e6, "M": 1e6}.get(m.group(2), 1))


def _token_trang_sau(r):
    for hanh_dong in r.get("onResponseReceivedEndpoints", []):
        muc = (hanh_dong.get("reloadContinuationItemsCommand") or
               hanh_dong.get("appendContinuationItemsAction") or {}).get("continuationItems", [])
        if muc and "continuationItemRenderer" in muc[-1]:
            return next(_duyet(muc[-1], "continuationCommand"), {}).get("token")
    return None


def lay_binh_luan(video_id, so_luong=100):
    """Binh luan cap 1 (khong lay tra loi), thu tu YouTube xep "hang dau". Khong luu ten nguoi viet.
    Tra ve list dict {comment_id, noi_dung, luot_thich, so_tra_loi, dang_luc}; loi mang -> tra phan da lay."""
    web = {"clientName": "WEB", "clientVersion": "2.20250101.00.00", "hl": "vi", "gl": "VN"}
    ket_qua = []
    try:
        d = _post("next", {"context": {"client": web}, "videoId": video_id})
        tiep = None  # token mo khu binh luan nam trong itemSectionRenderer "comment-item-section"
        for s in _duyet(d, "itemSectionRenderer"):
            if s.get("sectionIdentifier") == "comment-item-section" and not tiep:  # co 2 khu, khu sau co the rong
                tiep = next(_duyet(s, "continuationCommand"), {}).get("token")
        for _ in range(so_luong // 20 + 2):  # moi trang ~20 binh luan
            if not tiep or len(ket_qua) >= so_luong:
                break
            r = _post("next", {"context": {"client": web}, "continuation": tiep})
            for e in _duyet(r, "commentEntityPayload"):
                p, tb = e.get("properties", {}), e.get("toolbar", {})
                if p.get("replyLevel", 0):
                    continue
                ket_qua.append({"comment_id": p.get("commentId", ""),
                                "noi_dung": p.get("content", {}).get("content", ""),
                                "luot_thich": _so_like(tb.get("likeCountNotliked")),
                                "so_tra_loi": _so_like(tb.get("replyCount")),
                                "dang_luc": p.get("publishedTime", "")})
            tiep = _token_trang_sau(r)
            time.sleep(1)  # nghi giua 2 trang de YouTube khong chan
    except Exception:  # mang/YouTube chan: tra phan da lay, khong nem loi
        pass
    return ket_qua[:so_luong]
