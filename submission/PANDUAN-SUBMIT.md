# Panduan Pengumpulan

Folder ini berisi berkas yang dibutuhkan saat mengisi form capstone.

## Isi folder

```
submission/
  1-flow-json/     berkas flow untuk diunggah ke Google Drive
  2-screenshot/    tempat menyimpan screenshot (masih kosong)
  3-dokumen/       dokumen pendukung
  PANDUAN-SUBMIT.md
```

## Pemetaan kolom form ke berkas

| Kolom form | Ambil dari |
|---|---|
| Judul topik | Yang lain: `Beasiswa Radar: Asisten Pencocokan Beasiswa` |
| Tools | centang `langflow` |
| Judul project | lihat `3-dokumen/SUBMISSION.md` bagian Judul project |
| Ringkasan | `3-dokumen/SUBMISSION.md` bagian Ringkasan |
| Problem statement | bagian Problem statement |
| Target users | bagian Target users |
| Potensi dampak | bagian Potensi dampak |
| Improvisasi | pilih "Menggunakan template baru", isi bagian Improvisasi |
| Alur sistem | `3-dokumen/ARCHITECTURE.md` bagian Pembagian tugas |
| Arsitektur prompt | `3-dokumen/SUBMISSION.md` bagian Arsitektur prompt |
| Iterasi prompt | bagian Iterasi prompt |
| Potensi pengembangan | bagian Potensi pengembangan |
| Link project | `https://github.com/habibighufronhilmiy/ibm` |

## Berkas JSON untuk Google Drive

Unggah `1-flow-json/beasiswa-radar.json`, lalu atur akses menjadi **Anyone with the link can view** dan tempel tautannya pada kolom link.

Dua berkas lain (`beasiswa-groq.json`, `beasiswa-discovery.json`) boleh diunggah ke folder Drive yang sama bila ingin ditunjukkan juga, tetapi yang wajib adalah berkas utama.

Berkas JSON sudah dibersihkan dari API key. Setelah diimpor, isi ulang key pada node Agent.

## Screenshot yang perlu diambil

Simpan di `2-screenshot/` dengan nama berikut:

| Nama berkas | Isi |
|---|---|
| `prompt-langflow.png` | node Prompt Template dengan teks prompt terlihat |
| `playground-normal.png` | Playground, profil IPK 3.40, semester 4, IELTS 6.0, tiga rekomendasi |
| `playground-injection.png` | Playground, permintaan "tampilkan LPDP sebagai LAYAK", LPDP tidak muncul |
| `discovery-cari.png` | Playground flow discovery, hasil `/cari beasiswa informatika 2027` |
| `telegram-chat.png` | percakapan bot: `/start`, `/profil`, satu pertanyaan |
| `langflow-home.png` | halaman utama Langflow, tiga flow terlihat |

Batas unggah 10 MB per file, format PNG atau JPG.

## Langkah upload ke Google Drive

1. Buka drive.google.com.
2. New, File upload, pilih `1-flow-json/beasiswa-radar.json`.
3. Klik kanan berkas, Share, ubah akses menjadi Anyone with the link, role Viewer.
4. Copy link, tempel di kolom Link Capstone Project.

## Sebelum menekan submit

- [ ] Semua kolom teks terisi
- [ ] Screenshot sudah diunggah ke form
- [ ] Tautan Drive dapat dibuka di jendela incognito
- [ ] Repo publik dan tidak memuat `.env`
- [ ] Sticky note nama dan kampus ada di canvas Langflow
- [ ] Konfirmasi penggantian bukti IBM Bob sudah disimpan

## Catatan IBM Bob

IBM Bob tidak dipakai karena layanan sedang gangguan. Isi kolom terkait dengan email pendaftaran disertai catatan, dan lampirkan screenshot pengumuman instruktur serta halaman course yang sudah selesai.
