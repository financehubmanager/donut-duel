# REVISION REPORT — Donut Duel v2 (revisi pasca-R2)

- **Bounty:** Donut Duel: The 1 kg High-Protein Recipe
  (`u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731`, $2,
  winner-take-all 1st saja)
- **v1 ter-submit:** 01a22d4b-beb0-728b-8129-2b6e97ba63cc ("Graceful
  Magnet", "Golden Cloud Donuts", 988 karakter).
  R1 #250/2.898 (62,6%); **R2 #575/4.405, skor 562.579 (56,3%) —
  MEMBURUK**; field membesar 2.898 → 4.405. Final R3: 1 Des 21:00 WIB.
  Final heat: 500 teratas dev board → 3 ronde Swiss → playoff top 3 —
  v1 di #575 berada DI LUAR final heat; v2 harus naik ~75+ tempat.
- **Brief juri §23** (otoritas revisi; kriteria berurut): (1) resep
  lengkap berbasis 1 kg tepung protein tinggi, jumlah pasti, langkah
  bertiempo, 2 topping; (2) terdengar benar-benar lezat; (3) jelas
  untuk pemula; (4) pengukuran benar (hidrasi, ragi, garam dalam
  proporsi kerja); (5) menangani tepung protein tinggi dengan baik
  (resting + pengembangan gluten, 3 tips spesifik berguna).

## Kelemahan v1 yang konkret (dari brief + BUILD_REPORT)

(a) Kata "high-protein" TIDAK disebut eksplisit di teks (hanya
"1 kg flour" + "strong flour") — padahal itu subjek bounty dan
kriteria #1/#5. Juri membandingkan teks; teks yang menyebut
"1 kg high-protein flour" cocok langsung dengan wording kriteria #1.
(b) Glaze memakai tbsp/tsp, bukan gram — melemahkan kriteria #1/#4
soal jumlah pasti.

## Resep v2 — "Golden Cloud Donuts" (988 karakter, sama seperti v1)

```
GOLDEN CLOUD DONUTS - pillowy, crisp, golden. 1 kg high-protein flour (13% protein), makes 24.
DOUGH: high-protein flour 1000g, milk 450g, eggs 2 (100g), sugar 100g, butter 80g, salt 15g, instant yeast 11g, vanilla 1 tsp.
1. Stir yeast + 1 tbsp of the sugar into 35C milk; rest 10 min till foamy.
2. Mix flour, sugar, salt; add milk mix, eggs, vanilla. Rest 20 min (flour relaxes).
3. Knead 10-12 min till smooth (windowpane); work butter in.
4. Cover, rise 60-90 min at 28C till doubled.
5. Roll 1.5cm, cut 8cm rings, rest 30-40 min till puffy.
6. Fry 175-180C, 60-90 sec/side, till golden. Drain on a wire rack.
GLAZES: (1) Vanilla: 200g icing sugar + 45g milk + 2g vanilla. (2) Chocolate: 150g dark chocolate + 40g butter, melted; dip, sprinkle.
TIPS: 1. Keep oil 175-180C: cooler oil soaks in (greasy), hotter burns outside, raw inside. 2. Fry when puffy, poke springs back slowly; over-proofed rings collapse, soak oil. 3. Glaze warm, store airtight; seals moisture, keeps them soft.
```

## Perubahan v1 → v2 (diff lengkap, 8 titik)

| # | v1 | v2 | Alasan (kriteria) |
|---|---|---|---|
| 1 | Judul: "1 kg flour" | "1 kg high-protein flour (13% protein)" | k1/k5: subjek bounty disebut eksplisit; 13% = kadar protein standar tepung roti (12–14%) |
| 2 | DOUGH: "flour 1000g" | "high-protein flour 1000g" | k1: bahan utama dinamai sesuai brief di baris bahan |
| 3 | "(strong flour relaxes)" | "(flour relaxes)" | redundan setelah tepung dinamai high-protein 2×; hemat 7 karakter |
| 4 | "work in butter till silky" | "work butter in" | hemat 11 karakter; endpoint "till smooth (windowpane)" sudah mencakup seluruh pengulenan |
| 5 | "Roll 1.5cm thick" | "Roll 1.5cm" | hemat 6 karakter; "roll to 1.5cm" tetap jelas |
| 6 | "60-90 sec a side" | "60-90 sec/side" | hemat 2 karakter; singkatan standar |
| 7 | Glaze: "3 tbsp milk + 1/2 tsp vanilla" | "45g milk + 2g vanilla" | k1/k4: semua jumlah glaze kini gram (3 sdm susu ≈ 45 g; 1/2 sdt vanila ≈ 2 g) |
| 8 | "glaze seals moisture" | "seals moisture" | hemat 6 karakter; subjek (glaze) jelas dari konteks kalimat |

## Angka (tidak berubah — tetap terverifikasi)

Total adonan 1761 g (1000+450+100+100+80+15+11+5 vanila) → 24 × 73,4 g;
hidrasi 55%, ragi 1,1%, garam 1,5%, gula 10%, butter 8% — semua dalam
proporsi kerja. "1 tbsp of the sugar" tetap diambil dari 100 g gula
(bukan tambahan) — sengaja dipertahankan demi kejelasan pemula (k3),
sesuai catatan builder v1. Semua langkah bertiempo, 2 glaze, 3 tips
dipertahankan. Panjang: 988 karakter ASCII, margin 12 dari gate 1000.

## Yang TIDAK diubah (sengaja)

- Judul + kata sensorik ("pillowy, crisp, golden") — sudah bekerja
  untuk k2; tidak ada sinyal dari R1/R2 bahwa rasa adalah kelemahan.
- Semua angka bahan dan waktu/suhu — sudah terverifikasi independen.
- Tidak ada klaim gizi tambahan selain kadar protein tepung (13%),
  yang merupakan sifat standar tepung roti — bukan klaim hasil akhir.
- Tidak ada teks yang ditujukan ke juri — brief mengizinkannya, tapi
  tidak dibutuhkan untuk resep ini dan berisiko mengaburkan k1.

## Status

v2 ditulis di file ini saja — `main.py` masih v1 sampai sim-judge
memutuskan. Langkah berikut: tester (verifikasi v2) → sim-judge wajib
(v2 vs v1 + referensi eksternal kuat) → push → bundle → submit.
