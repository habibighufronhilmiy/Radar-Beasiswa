# Data Schema

## Format pada prompt (aktif)

Setiap beasiswa ditulis satu baris, dipisah `|`:

```
nama | penyandang | jenjang | jurusan | min_ipk | semester | ielts | deadline | dokumen | url
```

| Kolom | Tipe | Aturan |
|---|---|---|
| `nama` | string | Nama resmi beasiswa |
| `penyandang` | enum | Pemerintah / Pemerintah Daerah / Swasta / Kampus |
| `jenjang` | enum | S1 / D4 |
| `jurusan` | string | `semua` atau daftar jurusan |
| `min_ipk` | float | 0.00–4.00 |
| `semester` | string | rentang, contoh `2-8` |
| `ielts` | float | 0 berarti tidak disyaratkan |
| `deadline` | date | `YYYY-MM-DD` |
| `dokumen` | list | dipisah koma |
| `url` | string | halaman resmi |

## Format CSV (untuk pengembangan)

`data/beasiswa.csv` memakai kolom yang sama agar mudah diimpor ke Sheets/Astra DB.

## Aturan validasi

1. `min_ipk` dan `ielts` numerik; tidak boleh kosong.
2. `deadline` berformat ISO; baris dengan tanggal tidak valid ditolak.
3. `url` wajib ada dan bukan placeholder.
4. `semester` harus rentang `a-b` dengan `a <= b`.

## Status verifikasi (rencana discovery agent)

| Status | Arti | Boleh dipakai untuk skor? |
|---|---|---|
| `TERVERIFIKASI` | Field ditemukan pada halaman sumber | Ya |
| `PERLU CEK` | Field tidak ditemukan / sumber tidak bisa dibuka | Tidak (hanya ditampilkan sebagai kandidat) |

Tambahan kolom saat discovery aktif: `url_sumber`, `tanggal_akses`, `status_verifikasi`.

## Contoh baris

```
Beasiswa LPDP Reguler | Pemerintah | S1 | semua | 3.25 | 4-8 | 6.0 | 2027-03-31 | transkrip, ijazah, esai, rekomendasi, sertifikat bahasa | https://lpdp.kemenkeu.go.id
```
