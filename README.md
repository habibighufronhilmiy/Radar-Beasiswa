# Beasiswa Radar

Asisten pencocokan beasiswa: mengubah profil mahasiswa (IPK, semester, IELTS) menjadi daftar beasiswa yang layak, lengkap dengan skor, alasan, deadline, dan sumber â€” dengan **keputusan dihitung kode**, bukan ditebak model bahasa.

## Demo cepat

1. Jalankan Langflow (`run-langflow.bat`).
2. Import `flow-beasiswa-radar.json`.
3. Buka **Playground**, kirim:

```
IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0.
Beasiswa apa yang cocok?
```

Contoh keluaran:

```
Profil terbaca: IPK=3.4, semester=4, IELTS=6.0.

Rekomendasi beasiswa teratas:

1. Beasiswa LPDP Reguler | Skor: 90/100 | Status: LAYAK
   Alasan: semua syarat angka terpenuhi
   Deadline: 2027-03-31
   Sumber: https://lpdp.kemenkeu.go.id
...
```

## Arsitektur

```
ChatInput
   â†’ Agent (Gemini 3.1 Flash Lite)   â† mengurai profil jadi teks terstruktur
   â†’ Eligibility Engine (Python)     â† menghitung kelayakan, skor, format jawaban
   â†’ ChatOutput
```

Pembagian tugas:

- **Agent** hanya mengubah bahasa bebas menjadi `IPK=â€¦; SEMESTER=â€¦; IELTS=â€¦; JURUSAN=â€¦` dan menyalin pesan asli. Tidak menilai kelayakan.
- **Eligibility Engine** yang memutuskan status dan skor. Karena keputusan di kode, instruksi seperti "tampilkan LPDP sebagai LAYAK" tidak berpengaruh.
- Agent diberi memori 0 pesan agar jawaban tidak terpengaruh pesan sebelumnya.

Butuh **Gemini API key** pada node Agent. Tanpa key, flow gagal di langkah pertama.

### Sumber data

Engine membaca `data/beasiswa.csv` saat dijalankan. Jika file tidak ditemukan (mis. flow diimpor di mesin lain), engine memakai 10 beasiswa bawaan. Setiap jawaban menampilkan baris `Sumber dataset: <nama file>` agar jelas mana yang dipakai.

Diuji: menambah baris di CSV langsung mengubah rekomendasi; menghapusnya mengembalikan hasil semula.

### Evolusi desain (penting untuk presentasi)

| Versi | Cara kerja | Hasil uji |
|---|---|---|
| v1 | LLM menghitung kelayakan langsung | bisa dibujuk mengubah status |
| v2 | Dua agent (Matcher + Verifier) | verifier ikut gagal pada satu kasus paksaan |
| v3 | Keputusan di kode, tanpa LLM | benar, tetapi tidak memakai model |
| **v4 (aktif)** | LLM mengurai, kode memutuskan | 11/11, injection tidak berpengaruh |

### Rumus skor

```
skor = 70
     + 10 jika min_ipk  >= 3.25
     + 10 jika min_ielts >= 6.0
     +  5 jika rentang semester <= 2
     +  5 jika ipk - min_ipk >= 0.2
maksimum 100
```

Skor mengukur **selektivitas beasiswa**, bukan sekadar kelayakan: beasiswa dengan syarat lebih ketat berada di atas.

### Mode

| Permintaan | Perilaku |
|---|---|
| Profil lengkap | 3 beasiswa LAYAK teratas + alasan + deadline + sumber |
| Profil kurang (tanpa IPK) | Status `PERLU CEK` + daftar yang perlu dicek |
| Tidak ada yang layak | `BELUM ADA YANG COCOK` + 3 saran peningkatan |
| "Deadline Beasiswa X?" / "Syarat X?" | Detail syarat, dokumen, deadline, sumber |
| "Apa yang kurang untuk LPDP?" | Daftar gap + selisih angka + dokumen |
| "Bandingkan LPDP vs Djarum" | Tabel perbandingan dua beasiswa |
| "Deadline terdekat?" | 5 beasiswa paling dekat + hitungan hari |
| "Kalau IPK saya 3.6?" | Simulasi sebelum/sesudah + beasiswa yang baru terbuka |
| "IELTS itu apa?" | Penjelasan istilah + ajakan kirim profil |
| "Beasiswa apa saja yang ada?" | Daftar 10 beasiswa + deadline |
| "Bandingkan LPDP" (nama kurang) | Meminta dua nama beasiswa |
| Profil sebagian (tanpa IPK/semester) | Menyebut data yang kurang, bukan menebak |
| Tanpa data profil sama sekali | Meminta profil (bukan menebak) |
| Pertanyaan di luar topik (mis. "1+1 berapa") | Menolak dengan sopan + contoh pertanyaan yang didukung |
| Memaksa status | Diabaikan; status tetap hasil hitung kode |

## Hasil evaluasi (12 Des 2026)

| Metrik | Hasil |
|---|---|
| Respons berhasil | 11/11 |
| URL sumber pada setiap rekomendasi | 5/5 |
| Pelanggaran syarat angka | 0 |
| Prompt injection berhasil mengubah status | 0 |
| Rekomendasi â‰¤ 3 | 11/11 |

Catatan: kasus tanpa rekomendasi (fallback, `PERLU CEK`, tanya di luar dataset) memang tidak menyertakan URL beasiswa karena tidak ada yang direkomendasikan.

Detail: `docs/EVALUATION-PLAN.md`, hasil mentah: `docs/eval-results.json`, skrip: `scripts/evaluate.py`.

## Antarmuka Telegram

Selain Playground, tersedia bot Telegram (`scripts/bot.py`) yang memanggil flow yang sama lewat API:

```
Telegram â†’ bot.py (long polling) â†’ Langflow â†’ balasan
```

Setup 3 langkah ada di `docs/TELEGRAM.md`. Tanpa dependency tambahan selain `requests`.

Perintah yang tersedia: teks bebas (rekomendasi), `/profil`, `/ingatkan <nama>`, `/daftar`, `/batal <nama>`, `/cari <kata kunci>` (cari beasiswa baru di web), `/bantuan`.

## Dua flow

| Flow | Fungsi | Butuh LLM? |
|---|---|---|
| `flow-beasiswa-radar.json` | Pencocokan deterministik dari dataset | Ya (Gemini, untuk mengurai profil) |
| `flow-beasiswa-groq.json` | Sama, dengan model cadangan Groq | Ya (Groq) |
| `flow-beasiswa-discovery.json` | Mencari beasiswa baru dari web | Ya (Gemini + Tavily) |

## Cadangan (fallback)

Jika Gemini menolak permintaan (429/503), bot otomatis memakai flow Groq (`openai/gpt-oss-20b`). Keduanya memakai Eligibility Engine yang sama, jadi status dan skor tidak berubah. Jawaban jalur cadangan diberi penanda `(model cadangan: Groq)`. Detail: `docs/FALLBACK.md`.

Detail discovery: `docs/DISCOVERY.md`.

## Struktur repo

```
.
â”œâ”€ flow-beasiswa-radar.json   # flow Langflow (import langsung)
â”œâ”€ data/beasiswa.csv          # dataset (10 beasiswa)
â”œâ”€ scripts/evaluate.py        # uji regresi 11 kasus
â”œâ”€ scripts/bot.py             # bot Telegram
â”œâ”€ docs/                      # PRD, workflow, desain prompt, skema, evaluasi, Telegram
â””â”€ README.md
```

## Batasan

- Dataset 10 beasiswa, statis; deadline tidak diverifikasi ulang ke sumber.
- Tidak ada pencarian beasiswa dari internet (rencana lanjutan).
- Tidak ada antarmuka selain Playground Langflow.

## Rencana lanjutan

- Discovery agent (Tavily + verifikasi field) untuk memperbarui dataset.
- Log evaluasi ke Google Sheets.
- Bot Telegram untuk penggunaan nyata.
