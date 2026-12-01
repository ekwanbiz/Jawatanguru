---
name: pek-tugas
description: Bina dan deploy laman "Pek Tugas Guru" untuk sebuah sekolah. Guru taip emel DELIMa, koyak pek kad, belek kad tugas satu demi satu. Guna apabila pengguna minta pek tugas, kad tugas guru, agihan tugas gamified, atau mahu menyesuaikan templat ini untuk sekolah mereka. Use when asked to build, customise, update or deploy the Pek Tugas teacher duty-card site.
---

# Pek Tugas Guru

Satu fail `index.html`: tiada backend, tiada langkah bina, tiada kebergantungan selain Google Fonts.
Kekalkan begitu. Jangan pecahkan fail, jangan tambah framework.

Fail templat dan alat berada dalam folder skill ini (`${CLAUDE_PLUGIN_ROOT}` apabila dipasang sebagai plugin,
atau folder repo ini jika dibuka terus). Alat memerlukan Python 3 dan Node 18+.

## Apa yang pengguna dapat
- Laman statik di Vercel, contohnya `https://pek-tugas-sksaya.vercel.app`.
- Setiap guru taip emel DELIMa, dapat pek kad tugas mereka sendiri. Bintang ikut skor pemberatan.
- Skrin ringkasan: salin senarai, simpan sebagai gambar, lihat semula setiap kad, simpan satu kad sebagai PNG.
- Mod projektor untuk mesyuarat: QR besar, langkah, kira detik pelancaran.
- Kod QR 2400 px untuk projektor.

## Langkah kerja

### 0. Semak prasyarat dahulu
Jalankan `node -v`, `python3 --version`, `gh auth status`, `vercel whoami`. Jika ada yang tiada atau belum log masuk,
beritahu pengguna apa yang perlu dipasang (Node 18+, Python 3, GitHub CLI, Vercel CLI) atau perintah log masuk (`gh auth login`, `vercel login`),
dan tunggu mereka selesai sebelum meneruskan.

### 1. Kumpul maklumat (tanya sekali, jangan teka)
1. Nama sekolah penuh, contoh "SK Bukit Damai".
2. Tahun pek (lalai: tahun hadapan).
3. Nama unit yang membina laman, contoh "Unit ICT" (dipaparkan di belakang pek).
4. Nama projek Vercel yang dimahukan, contoh `pek-tugas-skbd`. Ia menjadi alamat `<nama>.vercel.app`.
5. Data tugas: CSV dengan lajur `nama,emel,unit,jawatan` dan pilihan `skor` atau `bintang` (lihat `alat/contoh.csv`).
   Unit: `K` Kurikulum, `H` HEM, `C` Kokurikulum, `P` Pentadbiran. Satu baris setiap tugas.
   Jika pengguna ada Google Sheet, minta mereka eksport tab itu sebagai CSV, atau bina CSV daripada apa yang mereka tampal.
   Tanya bagaimana bintang ditentukan, satu daripada tiga:
   - **Ada skor pemberatan** (0–30): lajur `skor`. 24+ = 5 bintang, 20–23 = 4, 15–19 = 3, 10–14 = 2, bawah 10 = 1.
   - **Tetapkan sendiri**: lajur `bintang` 1–5.
   - **Senarai sahaja**: tiada kedua-dua lajur; `jana.py` meneka bintang daripada jawatan (Guru Besar/PK 5, Ketua Panitia/Penyelaras/Setiausaha 4, Guru Kelas/Penasihat/Jurulatih 3, AJK/Pembantu 2, lain-lain 2). Tunjukkan hasil tekaan kepada pengguna dan tawarkan pembetulan dengan lajur `bintang`.
   - Jika sekolah tidak mahu bintang langsung (pemberatan sensitif), jalankan `jana.py --tanpa-bintang`: semua kad satu bingkai, tiada pil bintang.
6. Logo sekolah (PNG/WebP/SVG, segi empat sama, bawah 100 KB). Jika tiada, logo generik kekal.
7. Masa pelancaran serentak, jika mahu (pemboleh ubah `LANCAR` dalam fail; `null` = dimatikan).

### 2. Sediakan folder projek
```bash
mkdir pek-tugas-<singkatan> && cd pek-tugas-<singkatan>
cp "<folder skill>/index.html" . && cp -r "<folder skill>/alat" .
printf '.DS_Store\n*.csv\n!alat/contoh.csv\n.vercel\nnode_modules/\n' > .gitignore
```
Simpan CSV sebenar DI LUAR folder ini (atau pastikan `*.csv` dalam .gitignore). Emel dan nama sebenar tidak boleh masuk repo awam.

### 3. Jana data ke dalam index.html
```bash
python3 alat/jana.py /laluan/data.csv --sekolah "SK Bukit Damai" --unit "Unit ICT" --tahun 2027 --versi "Versi 1 Jan 2027"
python3 alat/jana.py --logo /laluan/logo.png        # pilihan
```
`jana.py` menulis blok `EMEL` (cincangan emel → kedudukan guru) dan `RAW` (`# NAMA` diikuti `UNIT|JAWATAN|SKOR`), dan melaporkan berapa bintang datang daripada skor, lajur bintang, atau tekaan.
`--tanpa-bintang` menetapkan `BINTANG_AKTIF = false` dalam fail; `--bintang` menghidupkannya semula.
Emel tidak disimpan; cincangan = `cincang('pek27|' + emel huruf kecil)`. Kira satu cincangan dengan `python3 alat/jana.py --cincang emel`.
Bintang: skor 24 ke atas = 5, 20–23 = 4, 15–19 = 3, 10–14 = 2, bawah 10 = 1 (fungsi `gred` dalam fail).

Ayat keterangan setiap kad dijana oleh peraturan `KHAS` (padanan jawatan penuh) dan `TOPIK` (padanan kata kunci) dalam fail.
Tanda `1` = disahkan daripada buku pengurusan, `0` = draf. Tambah peraturan baharu di situ jika sekolah ada jawatan yang tiada ayat sesuai.

### 4. Semak tempatan
Buka `index.html` dalam pelayar. Uji: emel contoh yang sah membuka pek; emel tidak wujud memaparkan ralat; koyak pek; ringkasan; mod projektor. Tiada ralat konsol.

### 5. Git dan GitHub (repo PRIVATE, kerana ada nama guru sebenar)
```bash
git init -b main && git add -A && git commit -m "Pek Tugas Guru <tahun>"
gh repo create pek-tugas-<singkatan> --private --source=. --remote=origin --push
```

### 6. Vercel (laman statik, tiada framework, tiada build command, output = root)
```bash
vercel project add pek-tugas-<singkatan>
vercel api /v9/projects/pek-tugas-<singkatan>/domains   # mesti menunjukkan <nama>.vercel.app
vercel link --yes --project pek-tugas-<singkatan>
vercel deploy --prod --yes
vercel git connect https://github.com/<akaun>/pek-tugas-<singkatan> --yes
```
Jika domain yang diberi bukan `<nama>.vercel.app` (nama sudah diambil orang lain), BERHENTI dan tanya pengguna nama lain. Jangan pilih sendiri.
`vercel link` mungkin menambah `.env*` ke .gitignore dan mencipta `.env.local`; buang `.env.local` jika tidak diperlukan.

### 7. Kod QR dan alamat dalam mod projektor
```bash
cd alat && npm install && cd ..
node alat/qr.mjs https://pek-tugas-<singkatan>.vercel.app
git add index.html && git commit -m "QR dan alamat laman" && git push
```
Skrip mengimbas semula PNG untuk mengesahkan alamat, menulis `qr/qr.png` dan `qr/qr.svg`, dan memasukkan SVG ke dalam mod projektor. Folder `qr/` boleh dikomit (hanya mengandungi alamat laman).

### 8. Semakan selepas deploy (laporkan setiap satu)
- Laman dibuka di alamat akhir dan baris versi betul.
- Emel tidak wujud memaparkan mesej ralat.
- "Simpan sebagai gambar" > "Muat turun" benar-benar memuat turun PNG.
- Tiada ralat dalam konsol pelayar.
- `<meta name="robots" content="noindex">` kekal.

## Kemas kini kemudian
- Tambah guru: tambah baris CSV dan jalankan `jana.py` semula, atau tambah blok di HUJUNG `RAW` dan masukkan cincangannya ke `EMEL` dengan kedudukan baharu. Menyisip di tengah mengubah kedudukan guru selepasnya.
- Tukar ayat kad: ubah `KHAS`/`TOPIK`.
- Pelancaran serentak: tetapkan `LANCAR = Date.parse('2027-01-05T08:00:00+08:00')`.
- Setiap `git push` ke `main` deploy semula secara automatik.

## Peraturan
- Jangan ubah reka bentuk atau tingkah laku kecuali diminta.
- Jangan masukkan emel sebenar, nombor pengenalan atau CSV sebenar ke dalam repo.
- Kekalkan satu fail HTML dan tag `noindex`.
- Tanya dahulu sebelum tindakan yang tidak diminta (contohnya mengubah nama projek, menjadikan repo awam).
