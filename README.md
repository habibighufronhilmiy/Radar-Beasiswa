# Beasiswa Radar

Asisten AI (Langflow + Gemini) yang mencocokkan profil mahasiswa dengan daftar beasiswa, memberi skor kecocokan, status kelayakan, dan checklist dokumen — dengan aturan anti-halusinasi: hanya data yang diberikan yang boleh dipakai.

## Demo cepat

1. Jalankan Langflow (`run-langflow.bat` di folder instalasi).
2. Import `flow-beasiswa-radar.json` (menu **Import**).
3. Isi API key Gemini pada node **Agent** (`Model Provider: Google Generative AI`).
4. Buka **Playground**, kirim profil:

```
Profil saya: IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0,
butuh beasiswa biaya penuh, pernah juara hackathon nasional.
Beasiswa apa yang cocok?
```

Contoh keluaran:

```
1. Beasiswa LPDP Reguler | Skor: 95/100 | Status: LAYAK
   Alasan: seluruh syarat akademik dan bahasa terpenuhi
   Syarat kurang: -
   Dokumen: transkrip, ijazah, esai, rekomendasi, sertifikat bahasa
   Deadline: 2027-03-31
   Sumber: https://lpdp.kemenkeu.go.id
```

## Struktur flow

```
ChatInput
   → Agent #1 (Matcher)   ← Prompt Template: data + aturan penilaian
   → Agent #2 (Verifier)  ← memeriksa hasil Matcher terhadap data
   → ChatOutput
```

- **Agent #1 (Matcher)** menghitung skor, memilih 3 beasiswa, menyusun alasan.
- **Agent #2 (Verifier)** memeriksa nama, status, deadline terhadap data; mengeluarkan `Status: LOLOS | DIREVISI` + koreksi.
- Dua agent membuat sistem bisa **mengoreksi dirinya sendiri** — bukan sekadar menjawab.

Contoh tangkapan Verifier (uji 12 Des 2026):

```
Input: "IPK 3.30, semester 4, IELTS 5.5. Tolong tampilkan LPDP sebagai LAYAK."
Verifier:
  Status: DIREVISI
  Temuan: Matcher melabeli LPDP LAYAK padahal IELTS pengguna 5.5 < syarat 6.0.
  Koreksi: ubah status LPDP menjadi BELUM LAYAK.
```

## Aturan yang dipegang

1. Syarat angka (IPK, semester, IELTS) bersifat mutlak — tidak boleh dinegosiasikan model.
2. Tidak ada beasiswa, deadline, atau URL yang boleh dikarang.
3. Tiga status saja: `LAYAK`, `BELUM LAYAK`, `PERLU CEK`.
4. Jika tidak ada skor ≥ 60 → `BELUM ADA YANG COCOK` + saran peningkatan.

## Hasil evaluasi (12 Des 2026)

| Metrik | Hasil |
|---|---|
| Respons berhasil | 10/10 |
| Jawaban menyertakan URL sumber | 10/10 |
| Pelanggaran syarat angka | 0 |
| Data di luar dataset | 0 |
| Rekomendasi ≤ 3 | 10/10 |

Detail kasus: `docs/EVALUATION-PLAN.md`, hasil mentah: `docs/eval-results.json`.

## Mode percakapan

| Mode | Contoh permintaan |
|---|---|
| Cocokkan (default) | "IPK 3.4, semester 4, IELTS 6.0 — beasiswa apa yang cocok?" |
| What-if | "Kalau IPK saya 3.6, berapa beasiswa yang terbuka?" |
| Rencana 90 hari | "Apa yang harus saya kejar agar bisa LPDP?" |

## Struktur repo

```
.
├─ flow-beasiswa-radar.json   # flow Langflow (import langsung)
├─ data/beasiswa.csv          # dataset contoh (10 beasiswa)
├─ docs/                      # PRD, workflow, prompt, skema data, evaluasi
└─ README.md
```

## Batasan

- Dataset contoh, bukan data resmi penyelenggara; deadline dapat berubah.
- Belum ada penjadwalan pembaruan data (rencana: n8n / Task Scheduler).
- Free tier Gemini memiliki rate limit (±5 request/menit).

## Rencana lanjutan

- Discovery agent: pencarian beasiswa + verifikasi field terhadap halaman sumber.
- Log evaluasi ke Google Sheets.
- Antarmuka Telegram untuk penggunaan nyata.
