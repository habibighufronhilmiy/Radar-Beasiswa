# Submission Checklist — Capstone

Status per 13 Des 2026.

## Item wajib pada form (`bit.ly/capstone-uni`)

| # | Item | Status | Bukti / catatan |
|---|---|---|---|
| 1 | Project Overview | ✅ | `docs/PRD.md` |
| 2 | Prompt Architecture (layering + iterasi) | ✅ | `docs/PROMPT-ARCHITECTURE.md` (v1–v4) |
| 3 | Screenshot prompt IBM Bob | ⚠️ | Diganti screenshot Agent Langflow — lihat `docs/BOB-ALTERNATIVE.md` |
| 4 | Screenshot Playground / hasil pengujian | ⬜ | **Belum** — ambil 3 kasus (normal, paksaan status, `/cari`) |
| 5 | Link project (tidak private) | ✅ | https://github.com/habibighufronhilmiy/ibm |
| 6 | Bukti eksplorasi IBM Bob | ⚠️ | Diganti screenshot pengumuman instruktur + Course 3 Completed |

## Artefak teknis (sudah ada di repo)

| Artefak | Lokasi |
|---|---|
| Flow utama (Gemini + engine) | `flow-beasiswa-radar.json` |
| Flow cadangan (Groq) | `flow-beasiswa-groq.json` |
| Flow discovery (Gemini + Tavily) | `flow-beasiswa-discovery.json` |
| Dataset | `data/beasiswa.csv` |
| Uji regresi 11 kasus | `scripts/evaluate.py`, `docs/eval-results.json` |
| Bot Telegram | `scripts/bot.py`, `docs/TELEGRAM.md` |
| Dokumentasi pendukung | `docs/PRD.md`, `WORKFLOW.md`, `PROMPT-ARCHITECTURE.md`, `DATA-SCHEMA.md`, `EVALUATION-PLAN.md`, `DISCOVERY.md`, `FALLBACK.md`, `BOB-ALTERNATIVE.md` |

## Yang masih harus dikerjakan

| Prioritas | Item | Perkiraan waktu |
|---|---|---|
| 1 | Konfirmasi instruktur soal penggantian bukti IBM Bob | 5 menit |
| 2 | Screenshot: canvas 3 flow, Playground 3 kasus, chat Telegram | 15 menit |
| 3 | Sticky note identitas (nama + kampus) di canvas | 2 menit |
| 4 | Video demo 2–3 menit | 30 menit |
| 5 | Submit capstone (`bit.ly/capstone-uni`) | 5 menit |
| 6 | Submit sertifikat 3 course (`bit.ly/sertificate-uni`) | 5 menit |

## Keamanan sebelum upload

- **Jangan unggah folder mentah** — di dalamnya ada `.env` (API key) dan `templates/` (backup flow berisi kredensial).
- Unggah lewat GitHub (sudah bersih) atau arsipkan hanya file yang dilacak Git:
  ```
  git archive --format=zip -o beasiswa-radar.zip HEAD
  ```

## Jadwal

| Item | Tenggat |
|---|---|
| Sertifikat 3 course | H+1 |
| Capstone | H+2 |
| Final certificate & transkrip | H+60 (otomatis, syarat: capstone disubmit) |
