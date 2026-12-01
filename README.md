# GESIT ULPL Maumere

**Sistem Monitoring & Pelaporan Terintegrasi ULPL Maumere**

Dashboard monitoring K3L, Lingkungan, Keamanan, Operasi, Pemeliharaan, dan Aset untuk
PLN ULPL Maumere. Satu file HTML statis (`index.html`) di GitHub Pages, tanpa backend.

- **Live:** https://gesitende-cmd.github.io/Gesit-ULPL-Maumere/
- **Repo:** https://github.com/gesitende-cmd/Gesit-ULPL-Maumere

## Login

| Gerbang | Kredensial |
|---|---|
| Login aplikasi | user `ULPL Ende` / password `123456` |
| Menu terproteksi (RABP, hapus dashboard K3, tautan) | `230799` |
| RKAP, Monitoring P0–P5, Database Kegiatan Usaha | `300925` |
| Sheet P0–P5 & Data Penyulang | `123456` |

> Kredensial masih memakai nilai warisan dari GESIT ULPL Ende — sengaja belum diubah agar
> akses tidak terkunci. Ganti sebelum dipakai produksi.

## Struktur

Tab utama (`setActiveTab`): `home`, `k3`, `lingkungan`, `keamanan`, `laporan`,
`pemeliharaan`, `aset`. Navigasi berupa modal overlay, bukan `<section>`.

Kartu K3L & KAM → Keselamatan, Kesehatan, Kerja: **Monitoring 1** (dengan tombol spiker
bisu/nyala), **Monitoring 2**, **Tambah Dashboard**, **Monitoring CSMS**.

## Mode Aman (aktif secara default)

Karena datanya masih milik ULPL Ende, aplikasi berjalan dalam **Mode Aman**: setiap kontrol
yang menunjuk aset Ende disembunyikan otomatis (19 kontrol — 8 Google Sheets, Drive SMP,
AppSheet, Portal-K3/Hiraysin-Ling/Ago, bit.ly/shorturl), dan spanduk peringatan muncul di
bawah layar.

| Tab | Kontrol tampil | Disembunyikan |
|---|---|---|
| Dashboard | 31 / 32 | 1 |
| K3L & KAM | 9 / 12 | 3 |
| Lingkungan | 4 / 12 | 8 |
| Keamanan | 19 / 22 | 3 |
| Laporan | 4 / 4 | 0 |
| Pemeliharaan | 4 / 8 | 4 |
| Aset | 1 / 1 | 0 |

Tidak ada yang dihapus — semuanya reversibel:

```js
// tampilkan semua (matikan mode aman)
localStorage.setItem('gesit_safe_mode', '0'); location.reload();
// atau lewat API
window.gesitSafeMode.matikan();
```

Tombol **Tampilkan semua** di spanduk melakukan hal yang sama. Untuk menyalakan lagi:
`window.gesitSafeMode.nyalakan()`.

Matikan Mode Aman hanya setelah aset Ende diganti dengan milik ULPL Maumere.

## Asal & status

Dibuat sebagai salinan GESIT ULPL Ende (`gesitende-cmd/Gesitulplende`) dengan branding
diganti ke ULPL Maumere: judul, subjudul sidebar, 36 frasa branding, nama logsheet, HAR,
dan tanda tangan dokumen. Logo PLN tetap (base64 di dalam file).

**Yang belum diganti — masih menunjuk aset ULPL Ende:**

| Kategori | Jumlah | Keterangan |
|---|---|---|
| Google Sheets | 8 | RKAP, P0–P5, Kegiatan Usaha, Logsheet, Form MFP, Form Patroli, Laporan BBM, 1 sheet terproteksi |
| Drive folder | 1 | `15KxfelZ6cVqLb6S-Ot43FMhyJRGY21iK` (folder SMP) |
| AppSheet | 1 | `7178d509-…` — Monitoring Saldo Material |
| GitHub Pages pihak ketiga | 3 | `Portal-K3`, `Hiraysin-Ling`, `Ago` |
| bit.ly / shorturl | 18+ | tautan form & laporan UIW NTT |

Untuk menjadikan dashboard ini benar-benar milik Maumere, ganti aset-aset di atas dengan
milik ULPL Maumere. Detail ID per aset ada di `inventaris_aset.json`.

## Deploy

Tanpa build step. Commit ke `main` → GitHub Pages build ~1 menit.

```bash
git add index.html && git commit -m "..." && git push origin main
```

Verifikasi dengan mencari penanda di HTML live (bukan header `Last-Modified` — halaman
disajikan `Cache-Control: max-age=600`):

```bash
curl -s "https://gesitende-cmd.github.io/Gesit-ULPL-Maumere/?v=$(date +%s)" | grep -c "<penanda>"
```

**Pitfall:** file repo memakai CRLF, GitHub Pages menyajikan LF. `diff` langsung akan
melaporkan ribuan baris berbeda padahal isinya sama — normalisasi dulu dengan `tr -d '\r'`.

## Custom domain

Belum dipasang. `gesitulplmaumere.com` belum terdaftar (NXDOMAIN per 1 Des 2026).
Bila domain sudah dibeli:

1. Tambah A record: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
2. Tambah CNAME `www` → `gesitende-cmd.github.io`
3. Simpan file `CNAME` berisi `gesitulplmaumere.com` di root repo
4. Set custom domain di Settings → Pages, lalu centang *Enforce HTTPS*
