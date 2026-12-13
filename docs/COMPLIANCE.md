# Kesesuaian dengan Deck (Track Langflow)

Diperiksa 13 Des 2026 terhadap materi "Track: Langflow — Capstone Project".

## Pola praktik (dari deck)

| Elemen deck | Status | Bukti |
|---|---|---|
| Tool: Langflow | ✅ | Tiga flow Langflow |
| Komponen Chat Input | ✅ | `ChatInput` di ketiga flow |
| Komponen Prompt | ✅ | `Prompt Template` → `Agent.system_prompt` (flow utama & Groq) |
| Komponen Agent | ✅ | Gemini 3.1 Flash Lite; Groq pada cadangan |
| Komponen Tools | ✅ | Tavily + URL (flow discovery) |
| Komponen Chat Output | ✅ | `ChatOutput` di ketiga flow |
| Uji di Playground | ✅ | 11 kasus (lihat `EVALUATION-PLAN.md`) |
| Export flow (Share → Export) | ✅ | 3 file `flow-*.json` |
| Nama + deskripsi flow diisi | ✅ | Diisi untuk ketiga flow |
| Sticky note identitas (nama + kampus) | ⬜ | **Harus ditambah manual** — API Langflow tidak menyediakan tipe komponen `note` |
| Use case berbeda dari 3 sample | ✅ | Beasiswa Radar (bukan SOP/Test Case/Doc-to-DB) |
| Dataset berbeda dari sample | ✅ | `data/beasiswa.csv` (10 beasiswa) |

## Item submission

| Item | Status |
|---|---|
| Project Overview | ✅ `docs/PRD.md` |
| Prompt Architecture (layer + iterasi) | ✅ `docs/PROMPT-ARCHITECTURE.md` (v1–v4) |
| Screenshot prompt IBM Bob | ⚠️ diganti screenshot Agent Langflow + `docs/BOB-ALTERNATIVE.md` |
| Screenshot Playground / hasil uji | ⬜ belum diambil |
| Link project non-private | ✅ GitHub |
| Bukti eksplorasi IBM Bob | ⚠️ diganti screenshot pengumuman + Course 3 Completed |

## Perbedaan yang perlu dijelaskan saat presentasi

1. **Keputusan kelayakan dihitung kode**, bukan LLM. Alasannya terdokumentasi: dua percobaan berbasis LLM (satu agent, lalu Matcher+Verifier) bisa dibujuk mengubah status; sekarang LLM hanya mengurai profil.
2. **Tidak memakai Astra DB.** Deck memakainya untuk RAG dokumen; proyek ini memakai dataset terstruktur 10 beasiswa sehingga vector store tidak diperlukan. Astra DB tetap disebut sebagai rencana lanjutan bila dataset menjadi ratusan dokumen.
3. **Tiga flow, bukan satu.** Pemisahan menjaga flow utama tetap cepat dan deterministik, sementara pencarian web dan fallback dipisah agar kegagalan satu bagian tidak menjatuhkan yang lain.

## Kesimpulan

Secara struktur dan artefak teknis: **sesuai**. Yang tersisa hanya item administratif dan pengambilan bukti (screenshot, video, sticky note, konfirmasi Bob).
