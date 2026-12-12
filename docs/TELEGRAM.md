# Bot Telegram

## Kenapa Telegram

- Gratis, tanpa verifikasi bisnis (beda dengan WhatsApp Cloud API).
- Tidak butuh URL publik: bot memakai long polling ke API Telegram.
- Juri bisa mencoba dari HP sendiri saat presentasi.

## Langkah

1. Buka **@BotFather** di Telegram → `/newbot` → ikuti instruksi → salin token.
2. Isi `.env`:
   ```
   TELEGRAM_BOT_TOKEN=123456:ABC...
   LANGFLOW_URL=http://127.0.0.1:7860
   LANGFLOW_API_KEY=...
   LANGFLOW_FLOW_ID=...
   ```
3. Pastikan Langflow berjalan.
4. Jalankan:
   ```
   python scripts/bot.py
   ```
5. Buka bot-mu (`t.me/<nama_bot>`), kirim `/start`, lalu kirim profil:
   ```
   IPK 3.40, semester 4, Teknik Informatika, IELTS 6.0
   ```

## Cara kerja

```
Telegram → bot.py (long polling) → Langflow API /api/v1/run/{flow} → balasan
```

Tidak ada dependency selain `requests` (sudah ada di venv Langflow).

## Perintah

Menu perintah otomatis muncul saat pengguna mengetik `/` di chat (didaftarkan lewat `setMyCommands` saat bot start).

| Perintah | Fungsi |
|---|---|
| `/start` | Mulai bot, sapaan singkat |
| `/bantuan` | Daftar semua perintah + penjelasan |
| `/profil <ipk> <semester> <ielts>` | Simpan profil sekali, dipakai otomatis untuk pesan berikutnya |
| `/profil` | Lihat profil tersimpan |
| `/ingatkan <nama>` | Pengingat otomatis H-7 dan H-1 |
| `/daftar` | Lihat pengingat aktif |
| `/batal <nama>` atau `/batal semua` | Hapus pengingat |

Perintah tak dikenal dibalas: "Perintah tidak dikenal. Ketik /bantuan untuk daftar perintah."

## Validasi

- IPK harus 0-4, IELTS 0-9, semester 1-14 (dicek di engine, pesan error jelas).
- Pengingat dilewati bila deadline sudah lewat.
- Error runtime dicatat ke `bot-error.log` (tidak mematikan bot).

Pengingat disimpan di `reminders.json` (lokal, tidak di-commit). Pemeriksaan dilakukan setiap loop polling (~30 detik), dan setiap pengingat hanya dikirim sekali per tahap.

## Batasan

- Laptop harus menyala dan skrip berjalan; kalau laptop sleep, bot berhenti dan pengingat tertunda.
- Pengingat dikirim saat bot aktif; tidak ada catch-up untuk tanggal yang terlewat.
- Maksimal 5 pengingat aktif per pengguna.
- Pesan dipotong per 4.000 karakter (batas Telegram 4.096).
- Tidak ada penyimpanan riwayat percakapan.
- Token bot harus dijaga; kalau bocor, revoke lewat BotFather (`/revoke`).

## Untuk demo

1. Jalankan bot 10 menit sebelum sesi.
2. Nonaktifkan sleep laptop.
3. Siapkan video cadangan kalau jaringan kampus memblokir Telegram.
