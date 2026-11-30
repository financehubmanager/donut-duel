# SIM_JUDGE_REPORT — Donut Duel (GOLDEN CLOUD DONUTS, 988 karakter)

- **Bounty:** Donut Duel: The 1 kg High-Protein Recipe (`u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731`)
- **Panel:** 30 Nov 2026 ~23:05 WIB, duel teks NEW (resep kita, 988 karakter, sha256 3855fa78…) vs baseline diagnostik (resep minimal valid 567 karakter, ditulis parent sebagai pembanding lemah — bukan entry orang lain).
- **Kriteria:** §23 judge-briefs.md (5 kriteria berurut: lengkap → lezat → jelas → pengukuran benar → penanganan tepung kuat).

## Hasil

- **Gemini gemini-3.5-flash (proxy utama): GAGAL — HTTP 429 (3 percobaan: timeout, 429, 429).** Tidak ada verdict Gemini.
- **DeepSeek (fallback): panel TIDAK VALID — kebingungan label.** Hasil mentah: B menang 2/2, margin +5, k1 (`/tmp/sim-dd-duel.json`).
  - Call 1 (urutan A,B): pemenang "B", alasan: "B is an actual donut recipe… A is a non-recipe anecdote" — faktanya terbalik: A (resep kita) ADALAH resep lengkap, B (baseline) juga resep. Model salah atribusi isi ke label.
  - Call 2 (urutan B,A): pemenang tercatat "B", TAPI alasan: "A is a full donut recipe, while B is a non-recipe anecdote, so A wins overwhelmingly" — alasan menyebut A menang, verdict menyebut B. Kontradiksi internal.
  - Kedua alasan sebenarnya memihak resep lengkap (resep kita); verdict yang tercatat tidak bisa dipercaya. Ini pola yang sama dengan "call2 alasan teks kontradiksi verdict (kebingungan label proxy)" di sim-judge news-image.
- **Kesimpulan: panel sim TIDAK menghasilkan sinyal yang dapat dipakai.** Bukan kekalahan (0-2 tercatat adalah artefak label), bukan kemenangan.

## Verdict: WORTH SUBMIT (weak)

- Alasan: tester independen LAYAK SUBMIT (0 KRITIS/SEDANG; determinisme + angka terverifikasi independen; kit check 4 passed/1 expected fail). Gerbang sim adalah proxy dan TIDAK BOLEH membunuh entry yang sudah LAYAK SUBMIT menurut tester. R1 cutoff 1 Des 05:00 WIB < 12 jam — verdict weak pun lanjut per aturan gerbang.
- Panel ulang dengan Gemini bila 429 reda TIDAK diperlukan sebelum submit (cutoff dekat; entry sudah terverifikasi tester). Bila Gemini pulih sebelum submit, panel boleh diulang sebagai catatan saja.
- Pelajaran: DeepSeek sebagai proxy duel teks rentan kebingungan label saat kedua teks berstruktur mirip (keduanya resep dengan format sama) — untuk duel teks, Gemini tetap proxy utama; DeepSeek hanya opini kedua, dan panel yang alasan-vs-verdict-nya kontradiksi = INVALID, bukan kalah.
