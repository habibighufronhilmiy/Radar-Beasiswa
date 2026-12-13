# Bot Telegram

## Fungsi

Bot memanggil flow Langflow lewat API. Berguna untuk penggunaan nyata dan sebagai bukti bahwa sistem bisa dipakai orang lain, bukan hanya di Playground.

## Perintah

| Perintah | Fungsi |
|---|---|
| teks biasa | Kirim profil atau pertanyaan |
| `/start` | Sapaan, menampilkan profil aktif bila ada |
| `/bantuan` | Daftar perintah |
| `/profil` | Lihat profil tersimpan |
| `/profil <ipk> <semester> <ielts>` | Simpan profil |
| `/ingatkan <nama>` | Pengingat H-7 dan H-1 |
| `/daftar` | Lihat pengingat aktif |
| `/batal <nama>` atau `/batal semua` | Hapus pengingat |
| `/cari <kata kunci>` | Cari beasiswa di web |

Perintah tak dikenal dibalas dengan arahan ke `/bantuan`.

## Menjalankan

1. Buat bot lewat @BotFather, salin token.
2. Isi `.env`:

```
TELEGRAM_BOT_TOKEN=...
LANGFLOW_URL=http://127.0.0.1:7860
LANGFLOW_API_KEY=...
LANGFLOW_FLOW_ID=...
LANGFLOW_FALLBACK_FLOW_ID=...
LANGFLOW_DISCOVERY_FLOW_ID=...
```

3. Jalankan `python scripts/bot.py`.
4. Buka `t.me/<nama_bot>`, kirim `/start`.

## Perilaku

- Profil disimpan di `profiles.json` dan disisipkan ke pesan berikutnya, kecuali pengguna menyebut nilai baru.
- Pengingat disimpan di `reminders.json`, dikirim pada H-7 dan H-1, dan dilewati bila deadline sudah lewat.
- Pesan non-teks dibalas arahan singkat.
- Ada jeda 3 detik per pengguna.
- Kesalahan dicatat ke `bot-error.log` dan tidak mematikan bot.

## Batasan

- Laptop harus menyala; tidak ada catch-up untuk pengingat yang terlewat.
- Pesan dipotong per 4.000 karakter mengikuti batas Telegram.
- Tidak ada penyimpanan riwayat percakapan.
- Token bot harus dijaga; bila bocor, revoke lewat BotFather.
