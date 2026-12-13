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

## Link Capstone Project

Isi dengan tautan repo: `https://github.com/habibighufronhilmiy/ibm`

Sudah dikonfirmasi ke instruktur bahwa link repo GitHub diperbolehkan, tidak wajib Google Drive. Pastikan repo publik.

Berkas JSON flow tetap tersedia di `1-flow-json/` bila reviewer ingin mengimpor langsung. Berkas itu sudah dibersihkan dari API key; setelah diimpor, isi ulang key pada node Agent.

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

## Langkah mengisi link

1. Buka repo `https://github.com/habibighufronhilmiy/ibm` di jendela incognito untuk memastikan bisa diakses tanpa login.
2. Tempel tautan itu pada kolom Link Capstone Project.
3. Opsional: lampirkan tautan berkas flow JSON bila form menyediakan kolom tambahan.

## Sebelum menekan submit

- [ ] Semua kolom teks terisi
- [ ] Screenshot sudah diunggah ke form
- [ ] Tautan repo dapat dibuka di jendela incognito
- [ ] Repo publik dan tidak memuat `.env`
- [ ] Sticky note nama dan kampus ada di canvas Langflow
- [ ] Konfirmasi penggantian bukti IBM Bob sudah disimpan

## Catatan IBM Bob

IBM Bob tidak dipakai karena layanan sedang gangguan. Isi kolom terkait dengan email pendaftaran disertai catatan, dan lampirkan screenshot pengumuman instruktur serta halaman course yang sudah selesai.
