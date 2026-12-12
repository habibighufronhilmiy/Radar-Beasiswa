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

## Batasan

- Laptop harus menyala dan skrip berjalan; kalau laptop sleep, bot berhenti.
- Pesan dipotong per 4.000 karakter (batas Telegram 4.096).
- Tidak ada penyimpanan riwayat; setiap pesan berdiri sendiri.
- Token bot harus dijaga; kalau bocor, revoke lewat BotFather (`/revoke`).

## Untuk demo

1. Jalankan bot 10 menit sebelum sesi.
2. Nonaktifkan sleep laptop.
3. Siapkan video cadangan kalau jaringan kampus memblokir Telegram.
