# Submission Checklist — Capstone

Sumber aturan: slide 125 deck Hacktiv8 × IBM SkillsBuild. Batas waktu: **H+2** setelah sesi kelas.

## Item wajib pada form (`bit.ly/capstone-uni`)

| # | Item | Status | File/bukti |
|---|---|---|---|
| 1 | Project Overview (judul, ringkasan, problem, target user) | ✅ | `docs/PRD.md` |
| 2 | Prompt Architecture (layering + iterasi) | ✅ | `docs/PROMPT-ARCHITECTURE.md` |
| 3 | Screenshot prompt IBM Bob | ⚠️ | Bob sedang down — konfirmasi ke instruktur |
| 4 | Screenshot Playground / hasil pengujian | ⬜ | Ambil dari Langflow setelah menjalankan 2–3 kasus |
| 5 | Link project (GitHub/Drive, tidak private) | ✅ | repo ini |
| 6 | Bukti eksplorasi IBM Bob (email trial + screenshot) | ⚠️ | Belum ada akses trial |

## Artefak teknis

| Artefak | Lokasi |
|---|---|
| Flow Langflow | `flow-beasiswa-radar.json` |
| Dataset | `data/beasiswa.csv` |
| Dokumentasi | `docs/` |
| Flow asli (tanpa kredensial) | `templates/` (tidak di-commit) |

## Yang harus dilakukan sebelum submit

1. Jalankan 3 skenario di Playground dan screenshot:
   - profil kuat → 3 LAYAK
   - profil lemah → BELUM ADA YANG COCOK
   - data kurang → PERLU CEK
2. Isi tabel hasil di `docs/EVALUATION-PLAN.md`.
3. Tanyakan ke instruktur: apakah bukti IBM Bob boleh diganti screenshot Langflow.
4. Pastikan repo publik dan `.env` tidak ter-commit.
5. Submit dan simpan bukti pengiriman (screenshot konfirmasi).

## Jadwal

| Item | Tenggat |
|---|---|
| Sertifikat 3 course (`bit.ly/sertificate-uni`) | H+1 |
| Capstone (`bit.ly/capstone-uni`) | H+2 |
| Final certificate & transkrip | H+60 (otomatis, syarat: capstone disubmit) |
