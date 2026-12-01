# TEST REPORT — Donut Duel: The 1 kg High-Protein Recipe

- **Bounty:** Donut Duel: The 1 kg High-Protein Recipe
- **Slug:** `u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731`
- **Entry:** "Golden Cloud Donuts" — `main.py` → `/output/entry.txt`
- **Tester:** independen (verifikasi ulang dari nol, klaim builder TIDAK dipercaya tanpa cek)
- **Tanggal:** 30 Nov 2026 ~22:55 WIB
- **Repo HEAD saat tes:** `7b05aa9` (tree bersih sebelum laporan ini)

## 1. Brief juri (RULES.txt, dibaca langsung dari kit)

- Gate: `/output/entry.txt` UTF-8, 1–1000 karakter, bukan hanya whitespace.
- Kriteria juri BERURUT: (1) resep lengkap untuk 1 kg tepung protein tinggi,
  jumlah pasti, langkah bertiempo, 2 topping; (2) terdengar lezat, proporsi
  yang dipercaya baker; (3) jelas untuk pemula: langkah urut, bahasa polos,
  semua waktu + suhu dinyatakan; (4) pengukuran benar: jumlah cocok untuk
  1 kg tepung protein tinggi, hidrasi/ragi/garam dalam proporsi kerja;
  (5) penanganan tepung protein tinggi baik (rest + pengembangan gluten)
  dan 3 tips spesifik dan berguna.
- Hadiah $2 winner-takes-all. Teks yang ditujukan ke juri diizinkan
  (entry ini tidak memakainya — tidak ada masalah).

## 2. Verifikasi eksekusi (dijalankan sendiri 2x oleh tester)

| Cek | Hasil |
|---|---|
| Run 1 sha256 | `3855fa780ffc2c4e8fd2f7407f9cd28e0d28997784eebadcad711320ea54c02e` |
| Run 2 sha256 | sama persis (byte-identik, `cmp` lolos) |
| Klaim builder | COCOK — sha256 identik dengan BUILD_REPORT.md |
| Panjang output | 988 byte = 988 karakter UTF-8, ASCII murni, tanpa newline akhir |
| Gate 1–1000 | Lolos, margin 11 karakter |
| Mode file output | 0644 (sesuai `os.chmod(..., 0o644)` di main.py) |
| Dependensi | stdlib saja — satu-satunya import `os` (makedirs/chmod) |
| Network / clock / random / env | TIDAK ADA (`grep` import/random/time/socket/environ/urllib/requests bersih; `os.environ` tidak dipakai) |

## 3. Hitung ulang angka resep (independen, dari file output)

Semua angka diambil dari `/output/entry.txt` hasil run tester, bukan dari
docstring builder.

- **Total adonan:** 1000 (flour) + 450 (milk) + 100 (eggs 2) + 100 (sugar)
  + 80 (butter) + 15 (salt) + 11 (yeast) + ~5 (vanilla 1 tsp) = **1761 g**.
  COCOK dengan klaim builder.
- **Per donat:** 1761 / 24 = **73,375 g**. Teks menulis "makes 24" dan
  builder menulis "~73 g". Cek yang diminta di brief tester: 24 × 73 = 1752 g
  vs total 1761 g — selisih 9 g (0,4 g/donat) murni pembulatan "about 73 g",
  BUKAN inkonsistensi. Geometri ring mendukung: ring 8 cm × 1,5 cm =
  ~75,4 cm³ ≈ 75 g adonan — konsisten dengan ~73 g.
- **Hidrasi:** (450 + 100) / 1000 = **55%** — pas untuk donat enriched (50–60%).
- **Ragi instan:** 11 / 1000 = **1,1%** ✓ (rentang kerja 0,8–1,5%).
- **Garam:** 15 / 1000 = **1,5%** ✓ (standar roti 1,5–2%).
- **Gula:** 100 / 1000 = **10%** ✓. **Butter:** 80 / 1000 = **8%** ✓.
- **Glaze (di luar total adonan — benar, karena topping):** vanilla
  ~245 g / 24 ≈ 10 g per donat; cokelat 190 g / 24 ≈ 8 g per donat.
  Keduanya masuk akal untuk celupan tipis.
- **Telur:** "eggs 2 (100g)" — 2 butir besar ≈ 100 g, konsisten.
- **"1 tbsp of the sugar"** (langkah 1) diambil dari 100 g gula total,
  bukan tambahan — total tetap 1761 g. Lihat KECIL-3 di bawah.

Tidak ada angka yang tidak konsisten atau tidak masuk akal. Semua
persentase baker cocok dengan klaim builder.

## 4. Penilaian terhadap 5 kriteria brief (berurut)

1. **Lengkap (1 kg, jumlah pasti, langkah bertiempo, 2 topping) — LULUS.**
   7 bahan bergramasi eksak (flour 1000g, milk 450g, eggs 2 (100g),
   sugar 100g, butter 80g, salt 15g, yeast 11g); 6 langkah bernomor;
   2 glaze (vanilla + chocolate); 3 tips. Satu catatan kecil: teks
   menulis "1 kg flour" tanpa kata "high-protein" (lihat KECIL-1).
2. **Terdengar lezat — LULUS.** Judul "pillowy, crisp, golden",
   "till silky", "till golden", "puffy"; proporsi baker (hidrasi 55%,
   ragi 1,1%) bisa dipercaya. Donat empuk, luar renyah tidak berminyak.
3. **Jelas untuk pemula — LULUS.** Langkah bernomor urut, bahasa polos,
   setiap waktu + suhu dinyatakan: 35C, 10 mnt, 20 mnt, 10–12 mnt,
   60–90 mnt @ 28C, 30–40 mnt, 175–180C, 60–90 detik/sisi.
   26 penanda waktu/suhu/ukuran ditemukan di teks.
4. **Pengukuran benar — LULUS.** Semua jumlah cocok untuk 1 kg tepung
   (bagian 3 di atas); hidrasi/ragi/garam dalam proporsi kerja. Glaze
   memakai tbsp/tsp, bukan gram (lihat KECIL-2) — standar untuk glaze
   dan tidak merusak kriteria ini, karena adonan intinya full-gram.
5. **Penanganan tepung protein tinggi — LULUS.** Rest 20 mnt dengan
   alasan eksplisit "(strong flour relaxes)" + uleni sampai windowpane
   — tepat untuk tepung kuat. 3 tips spesifik dan berguna: (a) jaga suhu
   minyak 175–180C + sebab-akibat greasy/burnt; (b) tes tusuk proof
   + bahaya over-proof; (c) glaze hangat + simpan kedap udara mengunci
   kelembapan. Ketiganya menjawab persis tiga janji brief
   (not greasy / rise fully / stay soft).

## 5. Kelengkapan repo

| Item | Hasil |
|---|---|
| `main.py` | Ada, entrypoint di root |
| `LICENSE` | Ada, MIT, copyright 2026 financehubmanager |
| `README.md` | Ada, badge make.fun + deskripsi + cara jalan + angka baker |
| `.makefun/owner.json` | Ada, wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` — COCOK dengan brief |
| `BUILD_REPORT.md` | Ada, lengkap (varian, angka, kriteria, kit check) |
| Git | HEAD `7b05aa9`, tree bersih sebelum laporan ini |

## 6. Cacat

### KRITIS — tidak ada
### SEDANG — tidak ada

### KECIL

1. **Kata "high-protein" tidak muncul di teks entry.** Teks menulis
   "1 kg flour" dan menangani tepung kuat ("strong flour relaxes",
   windowpane), jadi substansi kriteria 1/5 terpenuhi — konteks bounty
   yang memasok jenis tepungnya. Tapi penyebutan eksplisit "high-protein
   bread flour" akan mengunci kriteria 1 tanpa keraguan juri. Perbaikan
   butuh pemangkasan karena margin gate hanya 11 karakter ("high-protein "
   = +13 karakter; mis. hapus "golden" dari judul menghemat 7 karakter,
   total jadi ~993). Opsional — bukan syarat submit.
2. **Glaze memakai takaran sendok, bukan gram.** Vanilla glaze: "3 tbsp
   milk + 1/2 tsp vanilla". Standar resep dan tidak ambigu untuk glaze,
   tapi gram akan sedikit memperkuat kriteria 4. Opsional.
3. **"1 tbsp of the sugar" (langkah 1) bisa salah baca pemula absolut**
   sebagai gula tambahan di luar 100 g. Builder sudah mencatat ini dan
   menerimanya demi kejelasan total; konteks "of the sugar" cukup jelas.
   Opsional.

## 7. Verdict

**LAYAK SUBMIT** — 0 KRITIS, 0 SEDANG, 3 KECIL (semuanya opsional,
tidak menghalangi submit; perbaikan apa pun wajib menjaga gate ≤1000
karakter dan re-run determinisme + sim-judge sebelum submit).

Entry memenuhi kelima kriteria brief berurut, lolos gate karakter,
deterministik byte-identik dalam 2 run independen, dan semua angka
resep terverifikasi konsisten secara independen. Langkah berikut:
sim-judge (baru vs referensi) sebagai gerbang pra-submit, lalu
push → bundle → submit.


---

# TEST REPORT — v2 (revisi pasca-R2, 1 Des 2026 ~13:20 WIB)

- **Yang diuji:** resep v2 dari REVISION_REPORT.md ("Golden Cloud
  Donuts", 988 karakter) — dijalankan dari salinan uji di
  /tmp/donut-v2-test/main.py (main.py repo masih v1 sampai sim-judge
  memutuskan).
- **Hasil: LAYAK SUBMIT — 0 KRITIS / 0 SEDANG / 0 KECIL.**

## Verifikasi

- `python3 main.py` 2×: output byte-identik, sha256
  `f451399729fd6de3be4b257bed2dee3b02c8a2921945db69e6ba6916e9931cf4`
  (berbeda dari v1 `3855fa78…` — sesuai, isi berubah).
- Gate: 988 karakter UTF-8, ASCII, bukan hanya whitespace → LOLOS
  1–1000 (margin 12, sama seperti v1).
- Elemen wajib ada: 7 bahan bergramasi (1000g/450g/100g/80g/15g/11g/
  1 tsp), knead/rise/fry, 2 glaze (Vanilla, Chocolate), 3 tips,
  "high-protein" + "13% protein", glaze gram ("45g milk", "2g vanilla").
- 12 penanda waktu/suhu ditemukan (35C, 28C, 175–180C, semua durasi).
- Angka dihitung ulang dari output: total adonan 1761 g (24 × 73,4 g),
  hidrasi 55%, ragi 1,1%, garam 1,5%, gula 10%, butter 8% — semua
  cocok dengan angka v1 yang terverifikasi independen. Konversi glaze:
  3 sdm susu ≈ 45 g, 1/2 sdt vanila ≈ 2 g — jujur.
- Deterministik: stdlib saja, tanpa network/clock/random/env.

## Catatan

- Tidak ada cacat. Satu-satunya perubahan angka vs v1 adalah satuan
  glaze (tbsp/tsp → gram); total dan proporsi adonan tidak berubah.
- "13% protein" adalah kadar standar tepung roti (12–14%) — bukan
  klaim gizi hasil akhir.
