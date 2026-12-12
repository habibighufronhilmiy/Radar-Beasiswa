# PRD — Beasiswa Radar

## 1. Latar belakang

Mahasiswa melewatkan peluang beasiswa karena dua hal: tidak tahu beasiswa mana yang relevan dengan profilnya, dan tidak tahu syarat mana yang belum terpenuhi. Mencari manual di puluhan situs memakan waktu dan sering berakhir pada daftar yang tidak sesuai.

## 2. Problem statement

Bagaimana membantu mahasiswa mengetahui, dalam satu percakapan, beasiswa mana yang layak mereka lamar, mengapa, dan apa yang masih kurang — tanpa informasi yang dikarang?

## 3. Target user

- Primer: mahasiswa aktif semester 2–8 yang mencari beasiswa.
- Sekunder: pembimbing akademik / admin beasiswa kampus yang menjawab pertanyaan berulang.

## 4. Tujuan

1. Memberi 3 rekomendasi teratas berdasarkan profil.
2. Menjelaskan alasan skor dan syarat yang belum terpenuhi.
3. Menolak menjawab jika data tidak tersedia (anti-halusinasi).
4. Berjalan tanpa biaya (Gemini free tier, tanpa API berbayar).

## 5. User story

- Sebagai mahasiswa, saya ingin mengirim profil singkat dan mendapat daftar beasiswa yang relevan, agar tidak perlu membaca semua persyaratan.
- Sebagai mahasiswa dengan profil lemah, saya ingin tahu apa yang harus diperbaiki, agar punya rencana konkret.
- Sebagai pembimbing, saya ingin jawaban yang selalu menyertakan sumber, agar bisa diverifikasi.

## 6. Kebutuhan fungsional

| ID | Kebutuhan | Prioritas |
|---|---|---|
| F1 | Menerima profil bebas teks (IPK, semester, jurusan, IELTS, kebutuhan biaya, prestasi) | Wajib |
| F2 | Menghitung skor kecocokan 0–100 per beasiswa | Wajib |
| F3 | Menampilkan maksimal 3 teratas, urut skor | Wajib |
| F4 | Status LAYAK / BELUM LAYAK / PERLU CEK | Wajib |
| F5 | Menampilkan syarat yang belum terpenuhi | Wajib |
| F6 | Menampilkan dokumen yang dibutuhkan + deadline + URL sumber | Wajib |
| F7 | Fallback "BELUM ADA YANG COCOK" + 3 saran | Wajib |
| F8 | Mode tanya detail satu beasiswa | Nice to have |
| F9 | Log percakapan ke Google Sheets | Nice to have |

## 7. Kebutuhan non-fungsional

- **Akurasi:** syarat angka tidak boleh dilanggar (IPK < minimum = tidak layak).
- **Transparansi:** setiap rekomendasi menyertakan URL sumber.
- **Biaya:** nol (free tier).
- **Latensi:** < 15 detik per jawaban pada free tier.
- **Bahasa:** Indonesia, ringkas (maks 300 kata).

## 8. Kriteria sukses

- 10/10 kasus uji kepatuhan syarat angka benar.
- 0 kasus nama beasiswa/deadline/URL yang tidak ada di dataset.
- 100% jawaban menyertakan minimal satu URL sumber.

## 9. Di luar lingkup

- Pendaftaran otomatis ke portal beasiswa.
- Verifikasi status pendaftaran user.
- Pencarian real-time dari internet (rencana lanjutan).
- Aplikasi mobile.

## 10. Risiko

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Dataset cepat kedaluwarsa | Rekomendasi menyesatkan | Tampilkan tanggal data + label "cek sumber" |
| Model mengarang data | Kepercayaan hilang | Aturan prompt + verifikasi manual pada evaluasi |
| Rate limit free tier | Demo gagal | Uji berurutan, siapkan video |
