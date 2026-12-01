# Pek Tugas Guru

Laman "buka pek kad" untuk agihan tugas guru. Guru taip emel DELIMa, koyak pek, dan belek kad tugas mereka satu demi satu, lengkap dengan bintang ikut pemberatan, ringkasan untuk disalin atau disimpan sebagai gambar, dan mod projektor untuk mesyuarat.

Satu fail `index.html`. Tiada backend, tiada langkah bina, tiada pangkalan data. Hos percuma di Vercel.

Dibina oleh Mohd Syafid, dikongsi supaya sekolah lain boleh guna.

![Poster 1: ciri Pek Tugas Guru](docs/poster-1-ciri.png)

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

Unit: `K` Kurikulum, `H` HEM, `C` Kokurikulum, `P` Pentadbiran. Satu baris setiap tugas.

Bintang ditentukan dengan salah satu daripada tiga cara, boleh bercampur baris demi baris:

| Keadaan sekolah | Lajur | Bintang |
|---|---|---|
| Ada skor pemberatan tugas | `skor` 0–30 | 24+ = 5, 20–23 = 4, 15–19 = 3, 10–14 = 2, bawah 10 = 1 |
| Mahu tetapkan sendiri | `bintang` 1–5 | terus |
| Senarai tugas sahaja | tiada | diteka daripada jawatan: Guru Besar/PK 5, Ketua Panitia/Penyelaras/Setiausaha 4, Guru Kelas/Penasihat/Jurulatih 3, AJK/Pembantu 2 |

Tidak mahu bintang langsung? `python3 alat/jana.py --tanpa-bintang` mematikannya: semua kad satu bingkai, tiada pil bintang.

Kemudian deploy `index.html` ke mana-mana hos statik. Di Vercel: tiada framework, tiada build command, output = root. Sambungkan ke repo GitHub supaya setiap push deploy semula.

### 3. Cuba dahulu dengan data contoh
[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/oyendevlab/pek-tugas)

Emel contoh: `g-10000001@moe-dl.edu.my` hingga `g-10000007@moe-dl.edu.my`.

## Panduan pemasangan

![Poster 2: apa yang perlu disediakan](docs/poster-2-sediakan.png)

### Apa yang perlu ada pada komputer anda
| Perlu | Untuk apa | Semak |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) dengan akaun Claude | AI yang menjalankan langkah-langkah | `claude --version` |
| [Node.js](https://nodejs.org) 18 ke atas | alat kod QR | `node -v` |
| Python 3 | alat jana data | `python3 --version` |
| Git dan [GitHub CLI](https://cli.github.com) (`gh`) | simpan kod dan cipta repo | `gh auth status` |
| [Vercel CLI](https://vercel.com/docs/cli) | deploy laman | `vercel whoami` |

Akaun yang perlu: GitHub (percuma) dan Vercel (percuma, log masuk dengan GitHub). Log masuk kedua-duanya dahulu dengan `gh auth login` dan `vercel login`.

### Apa yang perlu anda sediakan
1. **Senarai tugas** dalam CSV dengan lajur `nama,emel,unit,jawatan`, satu baris setiap tugas. Dari Google Sheets: Fail > Muat turun > CSV. Lihat [alat/contoh.csv](alat/contoh.csv). Skor pemberatan tidak wajib: tambah lajur `skor` jika ada, lajur `bintang` 1–5 jika mahu tetapkan sendiri, atau biarkan dan bintang diteka daripada jawatan.
2. **Nama sekolah** penuh dan **tahun** pek.
3. **Nama projek Vercel**, contoh `pek-tugas-skbd`. Alamat laman menjadi `pek-tugas-skbd.vercel.app`.
4. **Logo sekolah** (pilihan): PNG atau WebP segi empat sama, bawah 100 KB.
5. **Nama unit** yang membina laman, contoh `Unit ICT` (dipaparkan di belakang pek).

### Langkah
![Poster 3: lima langkah](docs/poster-3-langkah.png)

1. Dalam Claude Code, pasang plugin:
   ```
   /plugin marketplace add oyendevlab/pek-tugas
   /plugin install pek-tugas@pek-tugas
   ```
2. Buat folder kosong untuk sekolah anda, letak CSV dan logo di dalamnya, dan buka Claude Code di situ.
3. Taip arahan, contohnya:
   > Bina pek tugas untuk SK Bukit Damai tahun 2027. Data dalam tugas.csv, logo dalam logo.png, nama projek Vercel pek-tugas-skbd, unit pencipta Unit ICT.
4. AI akan menyalin templat, menjana data, menguji di pelayar, mencipta repo GitHub **private**, deploy ke Vercel, menjana kod QR, dan melaporkan senarai semakan. Jika nama projek sudah diambil, ia akan berhenti dan bertanya.
5. Buka alamat laman, cuba emel anda sendiri, dan paparkan **Mod projektor** dalam mesyuarat untuk guru mengimbas.

### Kemas kini kemudian
Ubah CSV dan beri arahan "kemas kini data pek tugas daripada tugas.csv". Setiap push ke GitHub deploy semula secara automatik.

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
