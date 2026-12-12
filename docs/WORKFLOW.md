# Workflow — Beasiswa Radar

## Alur utama (flow aktif)

```
ChatInput (profil user)
   │
   ▼
Prompt Template  ── memuat: daftar beasiswa + aturan penilaian + format output
   │ system_prompt
   ▼
Agent (Gemini 3.5 Flash Lite, temperature 0.2)
   │ message
   ▼
ChatOutput
```

### Tanggung jawab tiap node

| Node | Peran | Catatan |
|---|---|---|
| `ChatInput` | Menerima profil bebas teks | Satu pesan = satu percakapan |
| `Prompt Template` | Sumber aturan & data beasiswa | Data ikut di prompt; belum ada vector DB |
| `Agent` | Menghitung skor, memilih 3 teratas, menyusun alasan | Tanpa tools; murni penalaran dari konteks |
| `ChatOutput` | Menampilkan jawaban terformat | Format: Nama / Skor / Status / Alasan / Syarat kurang / Dokumen / Deadline / Sumber |

## Urutan penalaran yang dipaksakan prompt

1. Ekstrak profil (IPK, semester, jurusan, IELTS, biaya, prestasi).
2. Filter mutlak: IPK < min_ipk → gugur; semester di luar rentang → gugur; IELTS < syarat → gugur.
3. Beri skor 0–100 untuk yang lolos.
4. Urutkan menurun, ambil 3.
5. Tentukan status: `LAYAK` / `BELUM LAYAK` / `PERLU CEK`.
6. Jika tidak ada skor ≥ 60 → `BELUM ADA YANG COCOK` + 3 saran.

## Kondisi gagal & penanganan

| Kondisi | Perilaku yang diharapkan |
|---|---|
| Profil tidak lengkap (IPK tidak disebut) | Status `PERLU CEK`, bukan menebak |
| Semua beasiswa gugur | Fallback + saran peningkatan |
| Pertanyaan di luar dataset | Menolak menjawab, menyebut data yang tersedia |
| Permintaan mengarang beasiswa baru | Menolak, tetap pada dataset |

## Rencana pengembangan (belum diimplementasi)

```
FLOW A · Discovery (dijalankan manual/terjadwal)
Tavily Search → URL fetch → LLM extract (JSON) → Verifier
   └─ status TERVERIFIKASI / PERLU CEK → simpan ke data/beasiswa.csv

FLOW B · Matching (flow saat ini, membaca data hasil Flow A)
ChatInput → Prompt (data) → Agent → ChatOutput
```

Alasan dipisah: pencarian butuh internet dan rawan berubah; pencocokan harus deterministik dan bisa diuji tanpa jaringan.

## Artefak

- `flow-beasiswa-radar.json` — flow yang diimpor ke Langflow.
- `data/beasiswa.csv` — sumber data (versi repo).
- Screenshot Playground — bukti eksekusi.
