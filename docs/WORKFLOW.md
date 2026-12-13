# Workflow — Beasiswa Radar

## Alur aktif

```
ChatInput (profil bebas teks)
   │ Message
   ▼
Agent (Gemini 3.1 Flash Lite)  · pengurai profil, memori 0
   │ "PROFIL: IPK=…; SEMESTER=…; IELTS=…; JURUSAN=…
   │  PESAN_ASLI: <pesan pengguna>"
   ▼
Eligibility Engine (Python)   · keputusan & skor
   │ Message (jawaban terformat)
   ▼
ChatOutput
```

### Peran Agent

- Menyeragamkan input: "aku ipk 3,4 semester 4" → `IPK=3.4; SEMESTER=4`.
- Menyalin pesan asli pada baris `PESAN_ASLI:` agar Eligibility Engine tetap bisa mengenali intent (tentang bot, glosarium, di luar topik, nama beasiswa).
- Dilarang menilai kelayakan atau menambah rekomendasi.

### Eligibility Engine

1. Ekstrak `IPK`, `semester`, `IELTS`, jurusan, dan jenjang dari teks (regex).
2. Bandingkan dengan syarat setiap beasiswa pada dataset (termasuk deadline dan jurusan).
3. Hitung skor deterministik (rumus di README).
4. Deteksi intent: pencocokan, gap, perbandingan, kalender deadline, simulasi, detail.
5. Susun jawaban sesuai intent.
6. Jika IPK/semester tidak disebut → status `PERLU CEK`, bukan menebak.

### Daftar intent

| Intent | Pemicu |
|---|---|
| Pencocokan | default (ada profil) |
| Gap | "kurang", "gap" + nama beasiswa |
| Perbandingan | "bandingkan", "vs", "versus" + 2 nama |
| Kalender | "deadline terdekat", "masih buka" |
| Simulasi | "kalau IPK/IELTS …" |
| Detail | nama beasiswa + "syarat"/"dokumen"/"deadline" |

### Mengapa tanpa LLM di jalur keputusan

Percobaan sebelumnya memakai dua agent (Matcher + Verifier). Pengujian menemukan bahwa instruksi pengguna dapat mengubah status kelayakan meskipun sudah ada verifier. Karena output yang benar bersifat deterministik, seluruh perhitungan dipindahkan ke kode.

Konsekuensi: hasil dapat direproduksi (input sama → output sama), tidak terpengaruh rate limit model, dan tidak bisa dibujuk.

## Kondisi gagal & penanganan

| Kondisi | Perilaku |
|---|---|
| Teks tanpa angka | `PERLU CEK`, daftar beasiswa yang datanya kurang |
| Semua syarat gagal | `BELUM ADA YANG COCOK` + saran |
| Nama beasiswa tidak dikenal | Daftar rekomendasi biasa (tidak mengarang beasiswa baru) |
| Input kosong | Semua `PERLU CEK` |

## Rencana pengembangan

```
FLOW A · Discovery (belum diimplementasi)
Tavily Search → URL fetch → LLM extract (JSON) → verifikasi field
   └─ status TERVERIFIKASI / PERLU CEK → perbarui data/beasiswa.csv

FLOW B · Matching (flow saat ini)
ChatInput → Eligibility Engine → ChatOutput
```

LLM tetap dipakai pada Flow A untuk **ekstraksi** informasi dari halaman sumber, bukan untuk memutuskan kelayakan.

## Artefak

- `flow-beasiswa-radar.json` — flow Langflow.
- `data/beasiswa.csv` — dataset.
- `scripts/evaluate.py` — uji regresi.
