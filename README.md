# Pek Tugas Guru

Laman "buka pek kad" untuk agihan tugas guru. Guru taip emel DELIMa, koyak pek, dan belek kad tugas mereka satu demi satu, lengkap dengan bintang ikut pemberatan, ringkasan untuk disalin atau disimpan sebagai gambar, dan mod projektor untuk mesyuarat.

Satu fail `index.html`. Tiada backend, tiada langkah bina, tiada pangkalan data. Hos percuma di Vercel.

Dibina untuk SK Putrajaya Presint 17(1) oleh Unit ICT, dikongsi supaya sekolah lain boleh guna.

## Tiga cara guna

### 1. Biar AI buat untuk anda (disyorkan)
Repo ini ialah plugin untuk [Claude Code](https://claude.com/claude-code). Dalam Claude Code:

```
/plugin marketplace add oyendevlab/pek-tugas
/plugin install pek-tugas@pek-tugas
```

Atau dari terminal:

```bash
claude plugin marketplace add oyendevlab/pek-tugas
```
```bash
claude plugin install pek-tugas@pek-tugas
```

Kemudian taip, contohnya:

> Bina pek tugas untuk SK Bukit Damai tahun 2027. Data ada dalam fail tugas.csv.

AI akan tanya apa yang kurang (nama projek Vercel, logo), jana data, deploy, jana kod QR, dan jalankan senarai semakan. Langkah penuh ada dalam [skills/pek-tugas/SKILL.md](skills/pek-tugas/SKILL.md), dalam format Agent Skills yang juga dibaca oleh Codex, Cursor dan agen lain (lihat `AGENTS.md`).

Tanpa pasang apa-apa: muat turun repo ini (Code > Download ZIP), buka Claude Code di dalam folder itu, dan beri arahan yang sama. `CLAUDE.md` akan membawanya ke skill tersebut.

### 2. Buat sendiri dengan alat yang disediakan
Perlu Python 3 dan Node 18+.

```bash
python3 alat/jana.py tugas.csv --sekolah "SK Bukit Damai" --unit "Unit ICT" --tahun 2027 --versi "Versi 1 Jan 2027"
python3 alat/jana.py --logo logo.png
cd alat && npm install && cd ..
node alat/qr.mjs https://nama-projek.vercel.app
```

Format CSV (lihat [alat/contoh.csv](alat/contoh.csv)):

```
nama,emel,unit,jawatan,skor
AMINAH BINTI YUSOF,g-10000001@moe-dl.edu.my,P,Guru Besar,30
```

Unit: `K` Kurikulum, `H` HEM, `C` Kokurikulum, `P` Pentadbiran. Satu baris setiap tugas. Bintang: skor 24 ke atas = 5, 20–23 = 4, 15–19 = 3, 10–14 = 2, bawah 10 = 1.

Kemudian deploy `index.html` ke mana-mana hos statik. Di Vercel: tiada framework, tiada build command, output = root. Sambungkan ke repo GitHub supaya setiap push deploy semula.

### 3. Cuba dahulu dengan data contoh
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/oyendevlab/pek-tugas)

Emel contoh: `g-10000001@moe-dl.edu.my` hingga `g-10000007@moe-dl.edu.my`.

## Privasi
- `index.html` tidak menyimpan emel, hanya cincangan (`cincang('pek27|' + emel)`). Emel tidak boleh dipulihkan daripada fail.
- Nama guru dan jawatan ada dalam fail. Repo sekolah anda mesti **private**. Repo ini awam kerana datanya rekaan.
- Laman membawa `<meta name="robots" content="noindex">`.

## Ciri
- Pek kad 3D yang dikoyak dengan leretan jari, bunyi, getaran dan muzik (boleh dimatikan).
- Kad dengan bintang 1 hingga 5, foil holografik yang mengikut jari, tetikus dan condongan telefon.
- Ringkasan: salin senarai, simpan sebagai gambar, tapis ikut unit, lihat semula setiap kad, simpan satu kad sebagai PNG.
- Mod projektor: QR besar, langkah, kira detik pelancaran serentak (`LANCAR`).
- Ayat keterangan kad dijana daripada peraturan `KHAS` dan `TOPIK` yang boleh ditambah.

## Lesen
MIT. Lihat [LICENSE](LICENSE).
