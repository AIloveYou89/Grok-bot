#!/usr/bin/env python3
"""Luu "ban hoc" cua video YouTube ve may: transcript + khung hinh, de agent doc va rut bai hoc.

Anh Minh 20/10/2026 18:16: "len youtube search tu khoa canva poster, tai het lyrics (transcript),
lay ca frame de hoc va tao skill". cao.py ghi Google Sheet (bang tra cuu); file nay luu ban hoc local.

Khung hinh KHONG tai video (Mac khong co yt-dlp, cam cai):
  - storyboard L2 cua YouTube: anh luoi 5x5, moi khung 160x90, cach nhau ~5 giay -> thay quy trinh/bo cuc,
    KHONG doc duoc chu nho;
  - maxres1/2/3 (1280x720, tu dong o ~25/50/75% video) + maxresdefault (thumbnail) -> doc duoc chi tiet.
Idempotent: file da co thi bo qua. Loi tung video ghi vao meta.json, khong dung ca me.

Chay:  python3 luu_ban_hoc.py --ra <thu_muc> --so 12 "tu khoa 1" "tu khoa 2" ...
       python3 luu_ban_hoc.py --ra <thu_muc> --kenh @GraFeeXa --so 500   (ca kenh)
       python3 luu_ban_hoc.py --ra <thu_muc> --playlist <link co list=> --so 500 --video <link le> ...
Ra:    <thu_muc>/<video_id>/{meta.json, transcript.txt, sb_00.jpg.., maxres1.jpg..} + <thu_muc>/danh_sach.csv
"""
import argparse
import csv
import json
import math
import pathlib
import time
import urllib.request

import yt

ANDROID = {"clientName": "ANDROID", "clientVersion": "20.10.38", "androidSdkVersion": 30, "hl": "vi"}
TRAN_LUOI = 8          # toi da 8 anh luoi storyboard/video (8x25 khung x 5s ~ 16 phut dau)
ANH_NET = ("maxresdefault", "maxres1", "maxres2", "maxres3")


def _tai(url, dich):
    """Tai 1 file neu chua co. Tra ve True neu file co mat sau khi chay."""
    if dich.exists() and dich.stat().st_size > 0:
        return True
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        du_lieu = urllib.request.urlopen(req, timeout=30).read()
    except Exception:
        return False
    dich.write_bytes(du_lieu)
    return True


def _url_luoi(spec, muc):
    """spec dang 'URL|w#h#so#cot#hang#ms#ten#sigh|...'; tra ve (danh sach URL anh luoi, so khung, ms/khung)."""
    phan = spec.split("|")
    goc, cap = phan[0], phan[1:]
    if not cap:
        return [], 0, 0
    muc = min(muc, len(cap) - 1)
    w, h, so, cot, hang, ms, ten, sigh = cap[muc].split("#")[:8]
    so_luoi = math.ceil(int(so) / (int(cot) * int(hang)))
    urls = []
    for n in range(min(so_luoi, TRAN_LUOI)):
        u = goc.replace("$L", str(muc)).replace("$N", ten.replace("$M", str(n)))
        urls.append(f"{u}&sigh={sigh}")
    return urls, int(so), int(ms)


def luu_video(v, goc):
    thu_muc = goc / v["video_id"]
    thu_muc.mkdir(parents=True, exist_ok=True)
    meta_p = thu_muc / "meta.json"
    meta = json.loads(meta_p.read_text(encoding="utf-8")) if meta_p.exists() else {}
    meta.update({k: v[k] for k in ("video_id", "tieu_de", "kenh", "thoi_luong", "luot_xem", "dang_luc")})
    meta["link"] = f"https://www.youtube.com/watch?v={v['video_id']}"
    meta.setdefault("tu_khoa", [])
    if v["tu_khoa"] not in meta["tu_khoa"]:
        meta["tu_khoa"].append(v["tu_khoa"])

    tp = thu_muc / "transcript.txt"
    if not tp.exists():
        t = yt.lay_transcript(v["video_id"])
        meta["transcript"] = {k: t.get(k, "") for k in ("trang_thai", "ngon_ngu", "loai")}
        if t["trang_thai"] == "ok":
            tp.write_text(t["noi_dung"], encoding="utf-8")
    meta["so_chu_transcript"] = len(tp.read_text(encoding="utf-8").split()) if tp.exists() else 0

    try:
        d = yt._post("player", {"context": {"client": ANDROID}, "videoId": v["video_id"]})
        spec = d.get("storyboards", {}).get("playerStoryboardSpecRenderer", {}).get("spec", "")
        urls, so_khung, ms = _url_luoi(spec, 2) if spec else ([], 0, 0)
        meta["storyboard"] = {"so_khung": so_khung, "ms_moi_khung": ms, "luoi": "5x5 khung 160x90",
                              "so_anh_luoi_tai": sum(_tai(u, thu_muc / f"sb_{i:02d}.jpg") for i, u in enumerate(urls))}
    except Exception as e:
        meta["storyboard"] = {"loi": type(e).__name__}
    meta["anh_net"] = [n for n in ANH_NET
                       if _tai(f"https://i.ytimg.com/vi/{v['video_id']}/{n}.jpg", thu_muc / f"{n}.jpg")]
    meta_p.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tu_khoa", nargs="*")
    ap.add_argument("--kenh", help="@handle hoac link kenh: lay moi video dai + Shorts cua kenh")
    ap.add_argument("--playlist", help="link hoac ma playlist (list=...): lay moi video trong playlist")
    ap.add_argument("--video", nargs="*", default=[], help="link/ma tung video le")
    ap.add_argument("--ra", required=True)
    ap.add_argument("--so", type=int, default=12)
    a = ap.parse_args()
    goc = pathlib.Path(a.ra)
    goc.mkdir(parents=True, exist_ok=True)
    da_xu_ly = {}
    viec = [(tk, lambda tk=tk: yt.tim_video(tk, a.so)) for tk in a.tu_khoa]
    if a.kenh:
        viec.append((f"kênh {a.kenh}", lambda: yt.video_cua_kenh(a.kenh, a.so)))
    if a.playlist:
        viec.append((f"playlist {a.playlist}", lambda: yt.video_cua_playlist(a.playlist, a.so)))
    for lk in a.video:
        viec.append((f"video {lk}", lambda lk=lk: yt.mot_video(lk)))
    for tk, lay in viec:
        ds = lay()
        print(f"[{tk}] tìm thấy {len(ds)} video", flush=True)
        for v in ds:
            v["tu_khoa"] = tk
            m = luu_video(v, goc)
            da_xu_ly[v["video_id"]] = m
            print(f"  {v['video_id']} · transcript {m['so_chu_transcript']} chữ · "
                  f"lưới {m.get('storyboard', {}).get('so_anh_luoi_tai', 0)} · ảnh nét {len(m['anh_net'])} · "
                  f"{m['tieu_de'][:60]}", flush=True)
            time.sleep(1)
    # danh sach gom MOI video dang co trong thu muc (ca lan chay truoc)
    hang = []
    for mp in sorted(goc.glob("*/meta.json")):
        m = json.loads(mp.read_text(encoding="utf-8"))
        hang.append({"video_id": m["video_id"], "tieu_de": m["tieu_de"], "kenh": m["kenh"], "thoi_luong": m["thoi_luong"],
                     "luot_xem": m["luot_xem"], "tu_khoa": "; ".join(m["tu_khoa"]), "so_chu_transcript": m["so_chu_transcript"],
                     "so_anh_luoi": m.get("storyboard", {}).get("so_anh_luoi_tai", 0), "so_anh_net": len(m["anh_net"]),
                     "link": m["link"]})
    with (goc / "danh_sach.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(hang[0]))
        w.writeheader()
        w.writerows(hang)
    co_tr = sum(1 for h in hang if h["so_chu_transcript"])
    print(f"TỔNG: {len(hang)} video · có transcript {co_tr} · có lưới {sum(1 for h in hang if h['so_anh_luoi'])} · "
          f"có ảnh nét {sum(1 for h in hang if h['so_anh_net'])} · lượt này xử lý {len(da_xu_ly)}")


if __name__ == "__main__":
    main()
