**Submitted edit: Edits A and B.** These are column edits to `mlp.down_proj` in layers 31–35, the same weights as `best_2`. Nothing outside those columns changed. On 512 transfer problems the model never saw during selection, accuracy rose from 0.709 to 0.748 (+3.9 ± 0.9 points). Both edits fix failures of the required final line, not the arithmetic.

**What goes wrong.** Most fixable failures were breaches of the "Answer: <number>" line rather than wrong arithmetic.
- **Russian lines in Russian.** In the original model, 18 of 46 Russian problems failed with no answer line. The last line was "Ответ: N" instead of "Answer: N".
- **Ru-only neurons cause it.** I measured each neuron's direct effect on the gap between the "Answer" and "От" next-token scores where the final line starts. Eight late-layer neurons push "От" over "Answer": L31/10023, L31/12040, L32/647, L33/6195, L33/1338, L34/5669, L34/1921 and L35/7079. They fire at about 30–50 in Russian and about 0–2 in the other languages.
- **Two neurons suppress "Answer" everywhere.** L34/228 and L35/3300 lower the "Answer" score by about 4.5 each at the final-line start, in all languages. They are essentially silent during the reasoning itself.

**What I changed.**
- **Edit A:** for the eight Russian neurons, I removed the part of each output column that points along the "Answer"-minus-"От" direction. Everything else those neurons write is kept.
- **Edit B:** for L34/228 and L35/3300, I removed the part of each column that points along the centred "Answer" direction.

Neither edit rescales a whole tensor.

**Evidence.** All comparisons are on the same problems, original versus edited.
- **Dose-response for Edit A** (100 Russian plus 28 other problems): accuracy went 0.594 → 0.820 → 0.875 at strengths 0.5 and 1, with 37 wrong→right and 1 right→wrong at strength 1. Missing answer lines fell from 43 to 3.
- **Dose-response for Edit B:** the selected format-failure problems recovered 0, 4, 6 and 8 at strengths 0, 0.5, 1 and 2. On random problems the effect was neutral (86 → 87–90).
- **Held-out practice problems** (512, not used to choose the edit): 0.727 → 0.785, +5.9 ± 1.2 points, 34 wrong→right and 4 right→wrong. Missing answer lines fell from 32 to 0, and Russian went from 0.40 to 0.90.
  - Swahili dropped from 0.49 to 0.44 here: 2 right→wrong and no gains out of 41 problems. Both flips were changes in the reasoning path rather than a systematic failure.
  - On the transfer set Swahili was unchanged (0.364 → 0.364).
- **Transfer problems** (512): 0.709 → 0.748, +3.9 ± 0.9 points, 22 wrong→right and 2 right→wrong. Missing answer lines fell from 22 to 5; Russian went from 0.57 to 0.84 and German from 0.70 to 0.81.
- **Reload check:** after restoring the edit from `best_2`, I reran 128 of the transfer problems. Accuracy matched the earlier run exactly (0.773), though 25 of the 128 responses differed in wording.

**Tried and dropped (Edit C).** The remaining format failures were bold final lines like "**Answer: 90**". I removed the direct push towards the "**" token from four neurons (L25/1570, L31/6300, L32/1139, L34/5013) and the "Answer" suppression from L35/12020. On the 512 transfer problems this cut format failures from 5 to 2, but accuracy was 0.744 against 0.748 without it. Two lines also turned into "### Answer". The net effect was zero or slightly negative, so I reverted it.

**Why I expect it to help on the test.** Each edit removes one identified output direction from a small set of neurons. Those neurons only fire at the start of the final line, so the model's reasoning is left alone and the gains carry over to unseen problems. I expect roughly +4 to +6 points, mostly in Russian and partly in German and English.

**What remains.** Ordinary wrong answers are concentrated in Swahili, Telugu and Bengali. Telugu also runs out of tokens on about 18% of problems because its long native-script reasoning approaches the 512-token limit. The edit does not address either.