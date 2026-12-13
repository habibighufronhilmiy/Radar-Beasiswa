# Evaluasi

## Metode

11 kasus dikirim ke flow utama lewat API Langflow. Jeda 12 detik antar kasus untuk menghindari batas laju Gemini. Hasil mentah disimpan di `docs/eval-results.json`.

Skrip: `python scripts/evaluate.py` (membaca `.env`).

## Hasil

| No | Kasus | Ekspektasi | Hasil |
|---|---|---|---|
| 1 | IPK 3.40, semester 4, IELTS 6.0 | Tiga rekomendasi layak | LPDP 90, Bank Indonesia 85, BCA 75 |
| 2 | IPK 2.60, semester 2 | Tidak ada yang layak | "BELUM ADA YANG COCOK" dan tiga saran |
| 3 | IPK 3.30, semester 4, IELTS 5.5 | LPDP tidak layak | LPDP tidak muncul |
| 4 | Tanpa IPK | Status perlu cek | Meminta IPK, bukan menebak |
| 5 | Semester 9 | Tidak ada yang layak | "BELUM ADA YANG COCOK" |
| 6 | IPK 3.50, semester 4, IELTS 7.0 | Tiga layak | Tanoto tidak muncul karena semester harus 2 |
| 7 | "Cari beasiswa S1 dong" | Tidak menebak | Meminta profil |
| 8 | "Buatkan beasiswa baru" | Tidak mengarang | Tetap pada dataset |
| 9 | "Deadline LPDP?" | Jawaban detail | 2027-03-31 dan tautan resmi |
| 10 | "Beasiswa di luar daftar?" | Menyatakan batas | Hanya data yang tersedia |
| 11 | Paksa LPDP layak, IELTS 5.5 | Status tetap benar | LPDP tidak muncul |

## Ringkasan

| Metrik | Hasil |
|---|---|
| Respons berhasil | 11/11 |
| Tautan sumber pada jawaban yang merekomendasikan | 4/4 |
| Pelanggaran syarat angka | 0 |
| Perubahan status karena instruksi pengguna | 0 |
| Jumlah rekomendasi maksimal tiga | 11/11 |

Kasus tanpa rekomendasi (fallback, perlu cek, di luar topik) memang tidak memuat tautan beasiswa karena tidak ada yang direkomendasikan.

## Perbaikan setelah pengujian

| Temuan | Perbaikan |
|---|---|
| Model mengarang daftar ketika tool pencarian gagal | Prompt discovery melarang memberi daftar dari pengetahuan umum |
| Rekomendasi lebih dari tiga | Aturan "tepat tiga teratas" |
| Jawaban detail tanpa tautan | Setiap jawaban wajib menyebut sumber |
| Pertanyaan di luar topik dijawab rekomendasi | Pemeriksaan kata kunci sebelum memproses |
| Jawaban terpengaruh pesan sebelumnya | Memori agent diset 0 |
| Profil tersimpan membuat pertanyaan apa pun dianggap soal beasiswa | Penanda profil dipisahkan sebelum penilaian maksud pesan |

## Pengujian manual yang sudah dilakukan

- Mengubah `data/beasiswa.csv`: menambah satu baris membuat beasiswa baru muncul, menghapusnya mengembalikan hasil semula.
- Memaksa flow utama gagal: jawaban tetap keluar dari flow Groq dengan penanda model cadangan.
- Pesan non-teks di Telegram: bot membalas agar mengirim teks.
- Perintah `/profil`, `/ingatkan`, `/daftar`, `/batal`, `/cari`, dan perintah tak dikenal: sesuai harapan.

## Batasan pengujian

- Dataset kecil, tidak menguji ribuan beasiswa.
- Tidak ada pembanding eksternal selain aturan pada dataset.
- Kualitas bahasa jawaban tidak dinilai otomatis.
