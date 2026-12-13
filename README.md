# Beasiswa Radar

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Langflow](https://img.shields.io/badge/built%20with-Langflow-6C5CE7)](https://www.langflow.org)
[![Python](https://img.shields.io/badge/python-3.12-3776AB)](scripts/bot.py)
[![Model](https://img.shields.io/badge/LLM-Gemini%20%7C%20Groq-1a73e8)](#arsitektur)

Alat bantu pencocokan beasiswa untuk mahasiswa. Kirim profil singkat (IPK, semester, jurusan, IELTS), lalu terima tiga beasiswa yang paling sesuai beserta skor, alasan, deadline, dan tautan resmi.

Dibuat untuk capstone IBM SkillsBuild x Hacktiv8. Seluruh flow dibangun di Langflow, dengan keputusan kelayakan dihitung kode, bukan oleh model bahasa.

## Contoh keluaran

```
Profil terbaca: IPK=3.4, semester=4, IELTS=6.0, jurusan=informatika

1. Beasiswa LPDP Reguler | Skor: 90/100 | Status: LAYAK
   Alasan: semua syarat angka terpenuhi
   Deadline: 2027-03-31
   Sumber: https://lpdp.kemenkeu.go.id

2. Beasiswa Bank Indonesia | Skor: 85/100 | Status: LAYAK
   ...
```

## Daftar isi

- [Cara menjalankan](#cara-menjalankan)
- [Arsitektur](#arsitektur)
- [Data](#data)
- [Hasil uji](#hasil-uji)
- [Bot Telegram](#bot-telegram)
- [Struktur repo](#struktur-repo)
- [Batasan](#batasan)

## Cara menjalankan

1. Jalankan Langflow (`run-langflow.bat`).
2. Buka `http://127.0.0.1:7860`, import `flows/beasiswa-radar.json`.
3. Buka node Agent, isi API key Gemini.
4. Klik Playground, kirim:

```
IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0
```

Untuk bot Telegram, lihat [docs/TELEGRAM.md](docs/TELEGRAM.md).

## Arsitektur

```mermaid
flowchart LR
    A[Chat Input] --> B[Prompt Template]
    B --> C[Agent Gemini]
    C --> D[Eligibility Engine]
    D --> E[Chat Output]
```

Agent hanya mengubah bahasa bebas menjadi data terstruktur (IPK, semester, IELTS, jurusan). Eligibility Engine yang memutuskan status dan skor.

Tiga flow yang dipakai:

| Flow | Fungsi | Model |
|---|---|---|
| [`flows/beasiswa-radar.json`](flows/beasiswa-radar.json) | Percakapan biasa | Gemini 3.1 Flash Lite |
| [`flows/beasiswa-groq.json`](flows/beasiswa-groq.json) | Cadangan saat Gemini menolak | Groq `openai/gpt-oss-20b` |
| [`flows/beasiswa-discovery.json`](flows/beasiswa-discovery.json) | Pencarian beasiswa (`/cari`) | Gemini + Tavily |

Detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Data

`data/beasiswa.csv` berisi 10 beasiswa dan dibaca saat runtime. Bila file tidak ditemukan, engine memakai data bawaan. Setiap jawaban menampilkan asal data yang dipakai.

Menambah baris di CSV langsung mengubah rekomendasi. Sudah diuji dengan menambah lalu menghapus satu baris.

## Hasil uji

| Metrik | Hasil |
|---|---|
| Respons berhasil | 11/11 |
| Tautan sumber pada setiap rekomendasi | 4/4 |
| Pelanggaran syarat angka | 0 |
| Perubahan status karena instruksi pengguna | 0 |

Kasus lengkap dan riwayat perbaikan: [docs/EVALUATION.md](docs/EVALUATION.md).
Skrip: `python scripts/evaluate.py`.

## Bot Telegram

```mermaid
flowchart LR
    U[Telegram] --> B[bot.py]
    B --> L[Langflow API]
    L --> R[Jawaban]
```

Perintah: teks biasa, `/profil`, `/ingatkan`, `/daftar`, `/batal`, `/cari`, `/bantuan`. Panduan: [docs/TELEGRAM.md](docs/TELEGRAM.md).

## Struktur repo

```
flows/                tiga flow Langflow, API key sudah dibersihkan
data/beasiswa.csv     dataset
scripts/bot.py        bot Telegram
scripts/evaluate.py   uji regresi 11 kasus
docs/                 PRD, arsitektur, evaluasi, submission, Telegram
submission/           berkas untuk pengumpulan
```

## Batasan

- Dataset 10 beasiswa, statis, deadline belum diverifikasi ulang ke sumber.
- Pencarian web bergantung pada Tavily dan struktur halaman sumber.
- Pengingat deadline hanya terkirim selama bot berjalan.
- Belum ada antarmuka web; tersedia Playground dan bot Telegram.
