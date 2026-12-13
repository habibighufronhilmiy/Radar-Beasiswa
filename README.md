# Beasiswa Radar

Alat bantu pencocokan beasiswa untuk mahasiswa. Pengguna mengirim profil singkat (IPK, semester, jurusan, IELTS), lalu menerima tiga beasiswa yang paling sesuai beserta skor, alasan, deadline, dan tautan resmi.

Project ini dibuat untuk capstone IBM SkillsBuild x Hacktiv8. Semua flow dibangun di Langflow, dengan keputusan kelayakan dihitung oleh kode, bukan oleh model bahasa.

## Cara menjalankan

1. Jalankan Langflow (`run-langflow.bat`).
2. Buka `http://127.0.0.1:7860`, lalu import `flows/beasiswa-radar.json`.
3. Buka node Agent, isi API key Gemini.
4. Klik Playground dan kirim:

```
IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0
```

Untuk bot Telegram, lihat `docs/TELEGRAM.md`.

## Arsitektur

```
ChatInput
  -> Prompt Template      instruksi ekstraksi tiga lapis
  -> Agent (Gemini)       mengubah bahasa bebas menjadi IPK/SEMESTER/IELTS/JURUSAN
  -> Eligibility Engine   menghitung kelayakan, skor, intent, format jawaban
  -> ChatOutput
```

Tiga flow yang dipakai:

| Flow | Fungsi | Model |
|---|---|---|
| `beasiswa-radar.json` | Semua percakapan biasa | Gemini 3.1 Flash Lite |
| `beasiswa-groq.json` | Cadangan bila Gemini menolak | Groq `openai/gpt-oss-20b` |
| `beasiswa-discovery.json` | Pencarian beasiswa baru (`/cari`) | Gemini + Tavily |

Dua flow pertama memakai Eligibility Engine yang sama, jadi hasil perhitungannya identik.

## Data

Data beasiswa ada di `data/beasiswa.csv` (10 baris) dan dibaca saat runtime. Kalau file tidak ditemukan, engine memakai data bawaan. Setiap jawaban menampilkan asal data yang dipakai.

Mengubah CSV langsung mengubah rekomendasi. Ini sudah diuji dengan menambah satu baris lalu menghapusnya kembali.

## Hasil uji

11 kasus dijalankan lewat API Langflow:

| Metrik | Hasil |
|---|---|
| Respons berhasil | 11/11 |
| Tautan sumber pada setiap rekomendasi | 4/4 |
| Pelanggaran syarat angka | 0 |
| Perubahan status karena instruksi pengguna | 0 |

Rincian kasus ada di `docs/EVALUATION.md`, hasil mentah di `docs/eval-results.json`, skrip di `scripts/evaluate.py`.

## Struktur repo

```
flows/                tiga flow Langflow (key sudah dibersihkan)
data/beasiswa.csv     dataset
scripts/bot.py        bot Telegram
scripts/evaluate.py   uji regresi 11 kasus
docs/                 PRD, arsitektur, evaluasi, submission, Telegram
```

## Batasan

- Dataset 10 beasiswa, statis, deadline belum diverifikasi ulang ke sumber.
- Pencarian web bergantung pada Tavily dan struktur halaman sumber.
- Pengingat deadline hanya terkirim kalau bot berjalan.
- Belum ada antarmuka web; tersedia Playground dan bot Telegram.
