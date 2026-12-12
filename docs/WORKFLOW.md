# Workflow — Beasiswa Radar

## Alur aktif

```
ChatInput (profil bebas teks)
   │ Message
   ▼
Eligibility Engine (Custom Component, Python)
   │ Message (jawaban terformat)
   ▼
ChatOutput
```

### Eligibility Engine

1. Ekstrak `IPK`, `semester`, `IELTS` dari teks (regex).
2. Bandingkan dengan syarat setiap beasiswa pada dataset.
3. Hitung skor deterministik (rumus di README).
4. Urutkan, ambil maksimal 3 yang `LAYAK`.
5. Susun jawaban: nama, skor, status, alasan, deadline, sumber.
6. Jika tidak ada yang layak → `BELUM ADA YANG COCOK` + 3 saran.
7. Jika pertanyaan menyebut nama beasiswa + kata "deadline"/"syarat" → jawab detail beasiswa itu.
8. Jika IPK/semester tidak disebut → status `PERLU CEK`, bukan menebak.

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
