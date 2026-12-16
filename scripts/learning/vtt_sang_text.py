#!/usr/bin/env python3
"""Doi phu de YouTube .vtt sang text thuan va ban co moc phut."""
import re
import sys
from pathlib import Path


def strip_tags(s):
    s = re.sub(r"<\d{2}:\d{2}:\d{2}\.\d+>", "", s)
    s = re.sub(r"</?c>", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip()


def doc_vtt(duong):
    raw = Path(duong).read_text(encoding="utf-8")
    cues = []
    for block in re.split(r"\n\s*\n", raw):
        lines = [ln.strip() for ln in block.splitlines() if ln.strip() and not ln.strip().startswith("NOTE")]
        lines = [ln for ln in lines if not ln.startswith(("WEBVTT", "Kind:", "Language:"))]
        if not lines:
            continue
        ts = None
        rest = []
        for ln in lines:
            m = re.match(r"(\d{2}:\d{2}:\d{2}\.\d+)\s+-->\s+(\d{2}:\d{2}:\d{2}\.\d+)", ln)
            if m:
                ts = (m.group(1), m.group(2))
            elif ts is not None:
                rest.append(ln)
        if not ts:
            continue
        text = strip_tags(" ".join(rest))
        if not text:
            continue
        h1, m1, s1 = ts[0].split(":")
        h2, m2, s2 = ts[1].split(":")
        start = int(h1) * 3600 + int(m1) * 60 + float(s1)
        end = int(h2) * 3600 + int(m2) * 60 + float(s2)
        cues.append((start, end, text))
    settled = [c for c in cues if (c[1] - c[0]) <= 0.05]
    use = settled if settled else cues
    clean = []
    for c in use:
        if clean and clean[-1][2] == c[2]:
            continue
        clean.append(c)
    return clean


def main():
    src = Path(sys.argv[1])
    clean = doc_vtt(src)
    plain = re.sub(r"\s+", " ", " ".join(c[2] for c in clean)).strip() + "\n"
    dest = src.with_suffix(".txt")
    dest.write_text(plain, encoding="utf-8")
    moc_lines, bucket_start, bucket = [], None, []
    for start, _end, text in clean:
        if bucket_start is None:
            bucket_start = start
        bucket.append(text)
        if start - bucket_start >= 30:
            mm, ss = divmod(int(bucket_start), 60)
            moc_lines.append(f"[{mm:02d}:{ss:02d}] " + " ".join(bucket))
            bucket_start, bucket = None, []
    if bucket:
        mm, ss = divmod(int(bucket_start), 60)
        moc_lines.append(f"[{mm:02d}:{ss:02d}] " + " ".join(bucket))
    moc = src.with_name(src.stem + ".moc.txt")
    moc.write_text("\n".join(moc_lines) + "\n", encoding="utf-8")
    print(f"{len(plain)} ky tu, {len(plain.split())} chu -> {dest}")
    print(f"{len(moc_lines)} dong moc 30s -> {moc}")


if __name__ == "__main__":
    main()
