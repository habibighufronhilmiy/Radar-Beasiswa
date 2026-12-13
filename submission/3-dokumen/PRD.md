# PRD

## Latar belakang

Mahasiswa melewatkan peluang beasiswa karena tidak tahu mana yang relevan dan apa yang masih kurang dari profilnya. Informasi tersebar, syaratnya berlapis, dan akses ke pembimbing terbatas.

## Tujuan

1. Memberi tiga rekomendasi teratas sesuai profil.
2. Menjelaskan alasan skor dan syarat yang belum terpenuhi.
3. Menolak menjawab bila data tidak tersedia.
4. Berjalan tanpa biaya API berbayar.

## Pengguna

Utama: mahasiswa aktif semester 2 sampai 8. Sekunder: pembimbing akademik dan admin beasiswa kampus.

## Kebutuhan fungsional

| Kode | Kebutuhan | Prioritas |
|---|---|---|
| F1 | Menerima profil bebas teks | Wajib |
| F2 | Menghitung skor dan status | Wajib |
| F3 | Menampilkan maksimal tiga beasiswa | Wajib |
| F4 | Menampilkan syarat yang belum terpenuhi | Wajib |
| F5 | Menampilkan deadline dan tautan resmi | Wajib |
| F6 | Fallback bila tidak ada yang layak | Wajib |
| F7 | Gap analysis, perbandingan, kalender, simulasi | Tambahan |
| F8 | Pencarian beasiswa di luar dataset | Tambahan |
| F9 | Pengingat deadline lewat bot | Tambahan |

## Kebutuhan non fungsional

- Keputusan kelayakan tidak boleh bergantung pada model bahasa.
- Setiap rekomendasi menyertakan sumber.
- Biaya nol.
- Jawaban di bawah 15 detik pada kondisi normal.

## Kriteria sukses

- Tidak ada pelanggaran syarat angka pada 11 kasus uji.
- Tidak ada data beasiswa yang tidak berasal dari dataset.
- Semua jawaban rekomendasi menyertakan tautan.

## Di luar lingkup

- Pendaftaran otomatis ke portal beasiswa.
- Verifikasi status pendaftaran pengguna.
- Aplikasi mobile.

## Risiko

| Risiko | Mitigasi |
|---|---|
| Dataset cepat kedaluwarsa | Tampilkan asal data dan tautan resmi |
| Model mengarang data | Keputusan di kode, discovery hanya melaporkan hasil pencarian |
| Batas laju penyedia model | Flow cadangan Groq |
