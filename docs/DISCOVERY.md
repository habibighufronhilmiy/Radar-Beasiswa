# Discovery Agent (pencarian beasiswa)

Status: **aktif** sejak 13 Des 2026 (Tavily key terpasang).

Flow kedua yang mencari beasiswa dari web ketika datanya tidak ada di dataset lokal.

## Arsitektur

```
ChatInput â†’ Agent (Gemini) â†’ ChatOutput
                 â”‚
                 â”œâ”€â”€ Tool: Tavily Search (pencarian web)
                 â””â”€â”€ Tool: URL (membuka halaman tertentu)
```

Berbeda dari flow utama, flow ini memakai LLM karena tugasnya bukan keputusan angka melainkan pencarian dan ekstraksi informasi.

## Aturan anti-halusinasi

System prompt melarang agent:

1. Melaporkan beasiswa yang tidak muncul di hasil pencarian.
2. Mengarang nama, syarat, deadline, atau URL.
3. Memberi daftar dari "pengetahuan umum" ketika pencarian gagal.

Jika tool gagal, jawaban yang benar adalah: *"Pencarian tidak tersedia saat ini."*

Contoh nyata (tanpa API key Tavily):

```
/cari beasiswa 2027 informatika
â†’ Pencarian tidak tersedia saat ini.

  Data dari pencarian web, verifikasi di situs resmi.
```

## Mengaktifkan pencarian

1. Daftar gratis di https://app.tavily.com (tanpa kartu kredit, Â±1.000 pencarian/bulan).
2. Salin API key (`tvly-...`).
3. Buka flow **Beasiswa Radar - Discovery** di Langflow.
4. Klik komponen **Tavily Search API** â†’ tempel key ke kolom **API Key** â†’ simpan.

Tanpa key, komponen gagal dan agent akan menjawab jujur bahwa pencarian tidak tersedia.

## Batasan

- Hasil bergantung pada mesin pencari dan struktur halaman sumber.
- Deadline di hasil pencarian sering tidak ada; agent menulis "perlu dicek".
- Tidak ada penyimpanan hasil; setiap permintaan melakukan pencarian baru.
- Rate limit free tier Tavily: Â±1.000 pencarian/bulan.
- Data tetap harus diverifikasi di situs resmi penyelenggara.

## Perbedaan dengan flow utama

| | Flow utama (Deterministic) | Flow Discovery |
|---|---|---|
| Sumber data | Dataset lokal 10 beasiswa | Web (Tavily/URL) |
| Keputusan kelayakan | Kode Python | Tidak ada; hanya informasi |
| Butuh API key | Tidak | Ya (Gemini + Tavily) |
| Risiko halusinasi | Nol (tidak ada LLM) | Ditekan lewat prompt, tetap ada |
| Perintah bot | teks biasa | `/cari <kata kunci>` |
