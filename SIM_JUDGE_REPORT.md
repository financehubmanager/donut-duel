# SIM-JUDGE REPORT — u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/donut-sim/new
- OLD: /tmp/donut-sim/old
- REF: REF-Thankful-#1 — known result: Thankful Judge FINAL #1, score ~873.341 (54 games); 669 chars
- Panggilan deepseek: 4 (max 8/run) | token total: 12258
- Panel win rate NEW: 1.00 (2.0/2 duel)

## Verdict: WORTH SUBMIT

new beats old and wins a majority of the panel; submit, then keep the reasons below for the next round

## Duel

### NEW vs OLD

- call order NEW-first: winner NEW margin +2, deciding criterion #1; reason: A wins the first criterion because it explicitly bases the recipe on 1 kg high-protein flour, and its exact glaze weights also help; B's slightly better high-protein wording does not outweigh that.
  - k1: A — A explicitly specifies 1 kg high-protein flour (13% protein), while B only says flour.
  - k2: tie — Both use the same enriched dough and frying tips, so they sound equally delicious.
  - k3: tie — Both are clear and sequential with all times and temperatures; A uses weights and B uses spoon measures for glaze.
  - k4: A — A gives exact gram measurements for the glaze, while B uses less precise tablespoons and teaspoons.
  - k5: B — B explicitly notes that strong flour relaxes and kneads butter in until silky, slightly better cues for high-protein flour.
- call order OLD-first: winner NEW margin +2, deciding criterion #1; reason: B wins the first criterion by explicitly basing the recipe on 1 kg high-protein flour, while A's later clarity and strong-flour handling advantages are not large enough to overturn that.
  - k1: B — B explicitly specifies 1 kg high-protein flour (13%), while A only says flour and mentions strong flour later.
  - k2: tie — Both sound appetizing with the same core proportions; B's high-protein flour and A's silky/strong-flour cues balance out.
  - k3: A — A uses slightly clearer beginner wording such as '1.5cm thick', 'till silky', and 'strong flour relaxes'.
  - k4: tie — Core hydration, yeast, salt, and sugar are identical and workable; the vanilla differences are minor.
  - k5: A — A gives more specific high-protein handling cues: strong flour relaxing and butter worked in until silky.
- **hasil duel: NEW (avg margin +2.0)**

### NEW vs REF-Thankful-#1

- call order NEW-first: winner NEW margin +5, deciding criterion #1; reason: Criterion 1 is decisive: Entry A is a complete, exact, timed donut recipe for 1 kg high-protein flour with two toppings, while Entry B is a non-recipe narrative. The later criteria also favor A because B cannot be evaluated as a donut recipe.
  - k1: A — Entry A is a complete 1 kg high-protein-flour donut recipe with exact amounts, timed steps, and two toppings; Entry B is not a recipe.
  - k2: A — Entry A gives credible details for soft, well-risen, crisp, non-greasy donuts; Entry B offers no donut recipe to assess.
  - k3: A — Entry A is sequential and beginner-friendly with explicit times and temperatures; Entry B is a narrative.
  - k4: A — Entry A provides precise measurements with workable hydration, yeast, and salt ratios; Entry B has none.
  - k5: A — Entry A handles strong flour with rests, windowpane kneading, and three specific frying/glazing tips; Entry B does not address flour handling.
- call order REF-Thankful-#1-first: winner NEW margin +5, deciding criterion #1; reason: Criterion 1 is decisive: Entry B is a complete, exact, timed donut recipe for 1 kg high-protein flour with two toppings, while Entry A is a non-recipe narrative.
  - k1: B — Entry B is a complete donut recipe with exact quantities, timed steps, and two toppings; Entry A is not a recipe.
  - k2: B — Entry B describes pillowy, crisp, golden donuts with credible baker proportions and frying guidance.
  - k3: B — Entry B gives ordered beginner-friendly steps with explicit times and temperatures.
  - k4: B — Entry B uses coherent hydration, yeast, salt, and sugar ratios for 1 kg high-protein flour.
  - k5: B — Entry B includes resting, gluten development, and three specific useful tips for strong flour.
- **hasil duel: NEW (avg margin +5.0)**

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Contact sheet: cover di atas muat 768x480, sisanya sebaris di bawah di sel kecil (140px), tidak pernah diperbesar; satu JPEG per entry.
- Outline: outline.txt bila ada, else teks dossier.json dipotong ~3.500 karakter, else daftar file + deklarasi pertama.
- Duel: tanpa seri, margin 1-5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.

## Batasan jujur

- Model proxy (deepseek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur 'apakah revisi mengalahkan versi lama / referensi DI MATA MODEL INI', bukan rank asli.
- 4 anchor house tidak diketahui (screenshot/dossier mereka tidak tersedia), jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss (Thankful: 3 game Swiss tidak cukup masuk playoff) tidak bisa disimulasikan dari duel.
- 1-2 duel per pasangan = sampel kecil; ulangi panel bila hasilnya split/imbang sebelum mengambil keputusan submit.