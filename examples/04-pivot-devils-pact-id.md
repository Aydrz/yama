# Example 04: Indonesian Pre-PRD `PIVOT`, `KEEP (Rubric-Locked)`, & `Scope Lock`

## User Prompt

> *"Tolong validasi ide aplikasi PKL sebelum buat PRD: rubrik wajib dosen mengharuskan login admin/petugas dan minimal 5 laporan PDF/cetak (harian, bulanan, inventaris, log, rekap). Selain itu saya mau tambah chatbot AI, dark mode, micro-frontend Next.js + Redis, dan bot notifikasi WhatsApp otomatis."*

## Expected Yama Response

```text
Verdict: PIVOT - Pertahankan syarat wajib rubrik PKL, pangkas seluruh stack spekulatif ke 1 monolith SSR + SQLite sebelum menyusun PRD.

**Asumsi (Gate 1):** Aplikasi dipakai internal di 1 lokasi PKL dengan tenggat semester berjalan dan anggaran server `$0`.
- **Do-Nothing (30d) & Sunk Cost:** Menunda membuat aplikasi menggagalkan syarat kelulusan PKL; beban rawat microservice/AI mengancam tenggat demo.
- **Kerapuhan Utama:** (1) Penguji menilai ketepatan fungsi & 5 laporan, bukan Redis/micro-frontend; (2) Chatbot AI dan WhatsApp gateway gagal pada biaya `$0`.

**Gate 2: Complexity Exorcism**
- **Swap Check:** Spreadsheet murni gagal memenuhi syarat aplikasi web + login + 5 laporan rubrik, sehingga aplikasi kustom tetap dibutuhkan dengan batas ketat.

| Element | Bucket | Cost / Reason |
| :--- | :--- | :--- |
| Login admin/petugas & 5 laporan PDF wajib | `KEEP (Rubric-Locked)` | Syarat mutlak kelulusan rubrik PKL |
| CRUD inventaris & transaksi harian (`<=3` alur inti) | `KEEP` | Inti operasional aplikasi |
| Dark mode UI | `DEFER` | Kunci `2+` minggu pasca-v1 stabil |
| Next.js micro-frontend + Redis | `BURN` | Over-engineering untuk 1 instansi |
| Chatbot AI & bot WhatsApp otomatis | `BURN` | Biaya API, rawan gagal saat demo, non-rubrik |

- **Leanest Viable Path:** Monolith web ringan (`Next.js` atau `Express/Flask` tunggal + `SQLite` lokal) + generator cetak/PDF A4 (`<=3` alur inti di luar mandat rubrik).
- **Stop Rule:** Hari ke-14 (H+14): autentikasi 2 peran dan `5/5` laporan PDF tervalidasi tanpa error = `PASS`; lewat `30` jam atau laporan gagal cetak = potong UI tambahan.

**Devil's Pact (Clauses I-V)**
- **I (Verdict & Swap):** `PIVOT` ke monolith lokal beranggaran `$0`; batalkan micro-frontend dan integrasi AI/WA.
- **II (Stack & Cap):** Monolith SSR/Web + SQLite (`<=3` alur inti + `KEEP (Rubric-Locked)` auth & 5 laporan PDF); `BURN` = Redis, micro-frontend, Chatbot AI, WhatsApp bot.
- **III (Deferred):** Dark mode terkunci `2+` minggu setelah `v1` stabil.
- **IV (Redlines & Kill Switch):** Nol rahasia/PII keras di repo, maks `30` jam bangun `v1`; bekukan tambahan fitur jika lewat tenggat.
- **V (Countersign):** **Execution Freeze** aktif (belum menulis `PRD.md` atau kode). Ketik setuju I-IV untuk menerbitkan `Scope Lock (Yama Pact)`, ajukan 1 perubahan blocker v1, atau pilih `KILL`.

*(Saat pengguna menyetujui Klausul V, keluarkan blok berikut agar siap disalin ke `PRD.md` atau `writing-plans`:)*

## Scope Lock (Yama Pact)
- **Authorized Verdict & Stack (Clause II):** `PIVOT` -> Monolith Web/SSR tunggal + SQLite lokal
- **KEEP Flows (`<=3` non-rubric + Rubric-Locked):**
  - `[Rubric-Locked]` Login Admin/Petugas & 5 Laporan PDF/Cetak resmi
  - CRUD data operasional utama & filter pencarian (`<=3` alur inti)
- **BURN (Forbidden in v1):**
  - Micro-frontend, Redis, Chatbot AI, Bot notifikasi WhatsApp
- **DEFER (`>=2` Steady Weeks Post-v1, Clause III):**
  - Dark mode UI
- **Redlines & Kill Switch (Clause IV):**
  - Max Build Hours: `30h` | Privacy/Single-Path Rule: `Nol PII/kredensial di repo` | Archive Trigger: `H+14 <5/5 laporan lulus = bekukan`
```
