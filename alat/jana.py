#!/usr/bin/env python3
"""Jana data Pek Tugas daripada CSV ke dalam index.html.

Penggunaan:
  python3 alat/jana.py data.csv [--html index.html] [--sekolah "SK Contoh"]
         [--unit "Unit ICT"] [--tahun 2027] [--versi "Versi 1 Jan 2027"] [--logo logo.png]
  python3 alat/jana.py --cincang g-12345678@moe-dl.edu.my      # kira cincangan sahaja

CSV (UTF-8, baris pertama tajuk): nama,emel,unit,jawatan,skor
  unit: K = Kurikulum, H = HEM, C = Kokurikulum, P = Pentadbiran
  Satu baris bagi setiap tugas. Guru yang sama diulang pada setiap baris tugasnya.
Emel tidak disimpan dalam index.html; hanya cincangannya.
"""
import argparse, base64, csv, mimetypes, re, sys, unicodedata
from pathlib import Path

M = 0xFFFFFFFF
def imul(a, b): return (a * b) & M
def cincang(s):
    a, b = 0x811c9dc5, 0x1b873593
    for ch in s:
        c = ord(ch)
        a = imul(a ^ c, 0x01000193)
        b = imul(b ^ c, 0x85ebca6b)
        b = ((b << 13) & M) | (b >> 19)
    return f"{a:08x}{b:08x}"

def kemas(v):
    v = unicodedata.normalize("NFKC", v or "").lower().strip()
    v = re.sub(r"^mailto:", "", v); v = re.sub(r"\s", "", v); v = re.sub(r"[.,;]+$", "", v)
    if v and "@" not in v: v += "@moe-dl.edu.my"
    return v

def baca(csv_path):
    guru, susunan = {}, []
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            nama = (row.get("nama") or "").strip().upper(); emel = kemas(row.get("emel"))
            unit = (row.get("unit") or "").strip().upper()[:1]; jaw = (row.get("jawatan") or "").strip()
            skor = (row.get("skor") or "0").strip()
            if not nama or not jaw: continue
            if unit not in "KHCP" or not unit: sys.exit(f"Unit tidak sah untuk {nama}: {row.get('unit')!r} (guna K/H/C/P)")
            if nama not in guru: guru[nama] = {"emel": emel, "tugas": []}; susunan.append(nama)
            if emel and not guru[nama]["emel"]: guru[nama]["emel"] = emel
            guru[nama]["tugas"].append(f"{unit}|{jaw}|{int(float(skor))}")
    return [(n, guru[n]) for n in susunan]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("csv", nargs="?"); ap.add_argument("--html", default="index.html")
    ap.add_argument("--sekolah"); ap.add_argument("--unit"); ap.add_argument("--tahun", type=int); ap.add_argument("--versi")
    ap.add_argument("--logo"); ap.add_argument("--cincang"); a = ap.parse_args()
    if a.cincang: print(cincang("pek27|" + kemas(a.cincang))); return
    html = Path(a.html); s = html.read_text(encoding="utf-8")
    if a.csv:
        data = baca(a.csv); emel = {}
        for i, (n, g) in enumerate(data):
            if not g["emel"]: print(f"Amaran: {n} tiada emel, tiada pek untuknya", file=sys.stderr); continue
            h = cincang("pek27|" + g["emel"])
            if h in emel: sys.exit(f"Emel berulang: {g['emel']}")
            emel[h] = i
        raw = "\n".join(f"# {n}\n" + "\n".join(g["tugas"]) for n, g in data)
        emel_js = "{" + ",".join(f'"{k}":{v}' for k, v in emel.items()) + "}"
        s, k1 = re.subn(r"const EMEL = \{.*?\};", "const EMEL = " + emel_js + ";", s, count=1, flags=re.S)
        s, k2 = re.subn(r"const RAW = `[\s\S]*?`;", lambda m: "const RAW = `" + raw + "\n`;", s, count=1)
        if not (k1 and k2): sys.exit("Blok EMEL atau RAW tidak dijumpai dalam index.html")
        print(f"{len(data)} guru, {sum(len(g['tugas']) for _, g in data)} tugas, {len(emel)} emel")
    if a.sekolah:
        s = s.replace("SK CONTOH", a.sekolah.upper()).replace("SK Contoh", a.sekolah)
    if a.unit: s = s.replace("Unit ICT</b>", a.unit + "</b>")
    if a.tahun: s = re.sub(r"\b2027\b", str(a.tahun), s)
    if a.versi: s = re.sub(r'<p class="versi">.*?</p>', f'<p class="versi">{a.versi}</p>', s, count=1)
    if a.logo:
        p = Path(a.logo); mt = mimetypes.guess_type(p.name)[0] or "image/png"
        uri = f"data:{mt};base64,{base64.b64encode(p.read_bytes()).decode()}"
        s, k = re.subn(r'const LOGO = "[^"]*";', lambda m: f'const LOGO = "{uri}";', s, count=1)
        if not k: sys.exit("Baris LOGO tidak dijumpai")
    html.write_text(s, encoding="utf-8"); print(f"Ditulis: {html}")

if __name__ == "__main__": main()
