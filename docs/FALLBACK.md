# Fallback Model (Groq)

## Masalah

Gemini free tier bisa menolak permintaan (429/503 "high demand"). Tanpa cadangan, bot berhenti menjawab.

## Solusi

Rantai percobaan di `scripts/bot.py`:

```
flow utama (Gemini)  ──gagal──▶  flow cadangan (Groq)  ──gagal──▶  pesan error
```

- Flow utama: **Beasiswa Radar (Agent)** — Gemini 3.1 Flash Lite.
- Flow cadangan: **Beasiswa Radar (Agent - Groq)** — `openai/gpt-oss-20b` via Groq.
- Keduanya memakai **Eligibility Engine yang sama**, jadi status dan skor tetap identik; hanya lapisan pengurai profil yang berbeda.
- Jawaban dari jalur cadangan diberi penanda `(model cadangan: Groq)` agar jelas.

## Konfigurasi

`.env`:

```
LANGFLOW_FLOW_ID=27eb6037-...
LANGFLOW_FALLBACK_FLOW_ID=b3504e1c-...
LANGFLOW_DISCOVERY_FLOW_ID=23107e42-...
```

Flow Groq membutuhkan API key Groq (gratis, https://console.groq.com/keys) yang ditempel di node Agent pada flow cadangan.

## Cara menguji fallback

1. Jalankan bot.
2. Rusak sementara `LANGFLOW_FLOW_ID` di `.env` (isi UUID palsu), atau matikan kuota Gemini.
3. Kirim pesan: bot harus tetap menjawab, dengan penanda model cadangan.
4. Kembalikan `LANGFLOW_FLOW_ID`.

Uji otomatis cepat (tanpa mengubah `.env`):

```python
import importlib.util
spec = importlib.util.spec_from_file_location("bot", "scripts/bot.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.LF_FLOW = "00000000-0000-0000-0000-000000000000"
print(m.ask_langflow("IPK 3.40, semester 4, IELTS 6.0"))
```

## Batasan

- Groq free tier punya batas harian per model; kalau keduanya habis, bot membalas pesan error.
- Model Groq bisa menghasilkan format berbeda; Eligibility Engine tetap menolak data yang tidak terbaca dan meminta profil.
- API key Groq disimpan di flow Langflow, bukan di repo. Ekspor flow harus dibersihkan (sudah dilakukan pada `flow-beasiswa-groq.json`).
