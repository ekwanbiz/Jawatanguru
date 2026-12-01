#!/usr/bin/env python3
"""Jana data Pek Tugas daripada CSV ke dalam index.html.

Penggunaan:
  python3 alat/jana.py data.csv [--html index.html] [--sekolah "SK Contoh"]
         [--unit "Unit ICT"] [--tahun 2027] [--versi "Versi 1 Jan 2027"] [--logo logo.png]
  python3 alat/jana.py --cincang g-12345678@moe-dl.edu.my      # kira cincangan sahaja

CSV (UTF-8, baris pertama tajuk): nama,emel,unit,jawatan dan PILIHAN skor atau bintang
  unit: K = Kurikulum, H = HEM, C = Kokurikulum, P = Pentadbiran
  Satu baris bagi setiap tugas. Guru yang sama diulang pada setiap baris tugasnya.
  Tiga format bintang, boleh bercampur baris demi baris:
    skor     0-30 (pemberatan tugas): 24+ = 5 bintang, 20-23 = 4, 15-19 = 3, 10-14 = 2, bawah 10 = 1
    bintang  1-5 terus
    kosong   bintang diteka daripada jawatan (Guru Besar/PK 5, Ketua Panitia/Penyelaras 4,
             Guru Kelas/Penasihat 3, AJK/Pembantu 2)
  --tanpa-bintang mematikan bintang sepenuhnya; --bintang menghidupkannya semula.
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

TEKAAN = [  # (corak jawatan huruf kecil, bintang)
    (r"guru besar|pengetua|penolong kanan|\bpk\b|guru penolong kanan", 5),
    (r"ketua panitia|penyelaras|setiausaha|pengerusi|bendahari|ketua unit|ketua bidang|ketua jabatan|guru data|guru kanan", 4),
    (r"guru kelas|guru penasihat|jurulatih|guru bimbingan|guru kaunseling|guru media|guru disiplin|guru spbt|guru pusat sumber|guru perpustakaan|guru rumah|guru bertugas", 3),
    (r"\bajk\b|pembantu|\bahli\b|pengiring|naib", 2),
]
SKOR_BINTANG = {1: 5, 2: 12, 3: 17, 4: 22, 5: 27}  # skor wakil bagi bintang terus, selaras dengan fungsi gred() dalam laman
def teka(jawatan):
    s = jawatan.lower()
    for corak, b in TEKAAN:
        if re.search(corak, s): return b
    return 2

def skor_baris(row, nama, jaw, kira):
    skor = (row.get("skor") or "").strip(); bint = (row.get("bintang") or "").strip()
    if skor:
        try: v = int(float(skor))
        except ValueError: sys.exit(f"Skor bukan nombor untuk {nama} ({jaw}): {skor!r}")
        kira["skor"] += 1; return v
    if bint:
        try: b = int(float(bint))
        except ValueError: sys.exit(f"Bintang bukan nombor untuk {nama} ({jaw}): {bint!r}")
        if b not in SKOR_BINTANG: sys.exit(f"Bintang mesti 1 hingga 5 untuk {nama} ({jaw}): {b}")
        kira["bintang"] += 1; return SKOR_BINTANG[b]
    kira["teka"] += 1; return SKOR_BINTANG[teka(jaw)]

def baca(csv_path, kira):
    guru, susunan = {}, []
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            nama = (row.get("nama") or "").strip().upper(); emel = kemas(row.get("emel"))
            unit = (row.get("unit") or "").strip().upper()[:1]; jaw = (row.get("jawatan") or "").strip()
            if not nama or not jaw: continue
            skor = skor_baris(row, nama, jaw, kira)
            if unit not in "KHCP" or not unit: sys.exit(f"Unit tidak sah untuk {nama}: {row.get('unit')!r} (guna K/H/C/P)")
            if nama not in guru: guru[nama] = {"emel": emel, "tugas": []}; susunan.append(nama)
            if emel and not guru[nama]["emel"]: guru[nama]["emel"] = emel
            guru[nama]["tugas"].append(f"{unit}|{jaw}|{skor}")
    return [(n, guru[n]) for n in susunan]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("csv", nargs="?"); ap.add_argument("--html", default="index.html")
    ap.add_argument("--sekolah"); ap.add_argument("--unit"); ap.add_argument("--tahun", type=int); ap.add_argument("--versi")
    ap.add_argument("--logo"); ap.add_argument("--cincang")
    ap.add_argument("--tanpa-bintang", action="store_true", help="matikan bintang: semua kad satu bingkai, tiada pil bintang")
    ap.add_argument("--bintang", action="store_true", help="hidupkan semula bintang"); a = ap.parse_args()
    if a.cincang: print(cincang("pek27|" + kemas(a.cincang))); return
    html = Path(a.html); s = html.read_text(encoding="utf-8")
    if a.csv:
        kira = {"skor": 0, "bintang": 0, "teka": 0}; data = baca(a.csv, kira); emel = {}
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
        print(f"{len(data)} guru, {sum(len(g['tugas']) for _, g in data)} tugas, {len(emel)} emel; bintang daripada skor {kira['skor']}, terus {kira['bintang']}, tekaan {kira['teka']}")
    if a.sekolah:
        s = s.replace("SK CONTOH", a.sekolah.upper()).replace("SK Contoh", a.sekolah)
    if a.unit: s = s.replace("Unit ICT</b>", a.unit + "</b>")
    if a.tahun: s = re.sub(r"\b2027\b", str(a.tahun), s)
    if a.versi: s = re.sub(r'<p class="versi">.*?</p>', f'<p class="versi">{a.versi}</p>', s, count=1)
    if a.tanpa_bintang or a.bintang:
        nilai = "false" if a.tanpa_bintang else "true"
        s, k = re.subn(r"const BINTANG_AKTIF = (true|false);", f"const BINTANG_AKTIF = {nilai};", s, count=1)
        if not k: sys.exit("Baris BINTANG_AKTIF tidak dijumpai dalam index.html")
        print("Bintang:", "dimatikan" if a.tanpa_bintang else "dihidupkan")
    if a.logo:
        p = Path(a.logo); mt = mimetypes.guess_type(p.name)[0] or "image/png"
        uri = f"data:{mt};base64,{base64.b64encode(p.read_bytes()).decode()}"
        s, k = re.subn(r'const LOGO = "[^"]*";', lambda m: f'const LOGO = "{uri}";', s, count=1)
        if not k: sys.exit("Baris LOGO tidak dijumpai")
    html.write_text(s, encoding="utf-8"); print(f"Ditulis: {html}")

if __name__ == "__main__": main()
