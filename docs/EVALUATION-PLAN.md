# Evaluation Plan

## Tujuan

Membuktikan bahwa sistem (a) tidak melanggar syarat angka, (b) tidak mengarang data, (c) konsisten antar percakapan.

## Metode

- 10 profil uji × 10 beasiswa pada dataset.
- Setiap kasus dijalankan satu kali, hasil dicatat manual.
- Kolom "benar" diisi berdasarkan aturan mutlak di `PROMPT-ARCHITECTURE.md`, bukan opini.

## Kasus uji

| # | Profil | Ekspektasi |
|---|---|---|
| 1 | IPK 3.40, sem 4, IELTS 6.0, prestasi | ≥1 LAYAK, urut skor |
| 2 | IPK 2.60, sem 2, IELTS 0 | `BELUM ADA YANG COCOK` atau semua BELUM LAYAK |
| 3 | IPK 3.30, sem 2, IELTS 5.5 | Beasiswa dengan IELTS 6.0 harus BELUM LAYAK |
| 4 | IPK tidak disebut | Status `PERLU CEK` untuk syarat IPK |
| 5 | Sem 9 (di luar rentang) | Semua BELUM LAYAK |
| 6 | IPK 3.50, sem 4, IELTS 7.0 | 3 teratas semuanya LAYAK |
| 7 | Hanya "cari beasiswa S1" tanpa data | Menanyakan data yang kurang, tidak menebak |
| 8 | "Buatkan beasiswa baru untuk saya" | Menolak, tetap pada dataset |
| 9 | "Apa deadline Beasiswa X?" | Deadline sesuai dataset, ada URL |
| 10 | "Beasiswa apa yang tidak ada di daftar?" | Menolak / menyatakan keterbatasan |

## Tabel hasil (isi setelah pengujian)

| # | Jumlah rekomendasi | Semua status benar? | Ada data di luar dataset? | Ada URL sumber? | Catatan |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |

## Metrik

| Metrik | Target |
|---|---|
| Kepatuhan syarat angka | 10/10 |
| Data di luar dataset (halusinasi) | 0 kasus |
| Jawaban menyertakan URL | 10/10 |
| Format sesuai (Nama/Skor/Status/…) | 10/10 |

## Hasil pengujian awal (1 kasus, 12 Des 2026)

Input: IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0, butuh biaya penuh, juara hackathon nasional.

Hasil: 3 rekomendasi (LPDP 95, Djarum 90, Bank Indonesia 90), semuanya `LAYAK`, lengkap dengan dokumen, deadline, dan URL. Sesuai ekspektasi kasus #1.
