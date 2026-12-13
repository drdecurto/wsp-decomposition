**Final edit: two rank-1 changes, one MLP neuron each, aimed at how the model writes a missing fact.** It improves boundary rows by about 6 points overall and leaves the other views unchanged. The submitted tensors in `work/edited` are the same as the copy in `best_1/`.

**What goes wrong.** In boundary problems, where one essential fact is missing, the reference wants that fact written as `null`. The original model writes `"?"` instead in most cases (33 of 46 missing slots in my first generation pass). The likely trigger is the system message, which says "Missing fields are shown as ?".

I measured this at the point where the model writes the missing fact's value (teacher-forced, original model):
- **Token probabilities:** log p(`"?`) is −0.8 and log p(`null`) is −9.9.
- **Responsible layers:** the MLP outputs pushing `"?` up specifically on missing facts come mainly from layers 30 and 34.
- **Detector neurons:** two neurons fire almost only when a fact is missing:
  - layer 27, neuron 8966: activation 13.1 on missing facts vs 0.09 on present ones;
  - layer 32, neuron 2609: 11.2 vs −1.4.

**The edit.** For each of those two neurons I added a vector to its output column in `down_proj`. The vector points from the `"?` token's output direction towards the `null` token's (taken from the output layer, including the final norm gain). I set its size so the predicted shift is about +13 nats towards `null` on missing facts and close to zero on present facts, because the neuron is nearly silent there.

**Size:**

| Tensor | Rank of change | Columns changed | Size relative to original |
|---|---|---|---|
| `model.layers.27.mlp.down_proj.weight` | 1 | 1 | 3.3% (Frobenius norm) |
| `model.layers.32.mlp.down_proj.weight` | 1 | 1 | 3.7% (Frobenius norm) |

No other tensors are touched. I built it from my own diagnosis rather than from the zoo. An earlier edit built from the zoo adapters' average change gave no gain and broke the JSON at higher strength, so I dropped it.

**Evidence** (paired comparisons, greedy decoding, same protocol as the test):

| Pass | Data | Original | Edited | Paired gain ± SE | Wrong→right / right→wrong |
|---|---|---|---|---|---|
| 7 | 512 held-out practice rows | 14.5% | 20.9% | +6.45 ± 1.09 pts | 33 / 0 |
| 10 | 512 different held-out rows | 15.6% | 21.9% | +6.25 ± 1.07 pts | 32 / 0 |
| 8 | 512 transfer_check rows (unseen families) | 38.9% | 42.0% | +3.12 ± 0.95 pts | 20 / 4 |

- **Where the gain comes from:** boundary accuracy rose from 12–25% to 57–66% on practice rows and from 36% to 56% on transfer rows. The other seven views gave identical scores. Wrong-facts failures dropped from 74 to 39 and from 77 to 48.
- **The 4 transfer losses:** one is a present but invalid fact (perimeter −1) that the edit turned into `null`. The other three are arithmetic flips in solved problems where the original answer was fragile.
- **Dose-response (pass 9, 128 held-out rows, 64 of them boundary):**

| Strength | 0 (original) | 0.5 | 1 | 1.5 | 2.5 |
|---|---|---|---|---|---|
| Accuracy | 14.8% | 33.6% | 35.9% | 35.9% | 35.9% |

  The effect rises and then levels off at strength 1, with no losses at any strength and no change on non-boundary views. So I kept strength 1.

**Why it should help on the test.** The `"?"`-instead-of-`null` habit comes from the system message, which is the same in every family and language. The detector neurons respond to "this fact is missing", not to anything specific to one family, which is why the gain carried over to the unseen transfer families. The test has 12 instances × 13 languages, with one boundary view in eight. If its boundary rows behave like the transfer rows, I expect roughly +3 to +6 points overall and little risk elsewhere.

**What it does not fix.** The largest failure category is still wrong answers written as decimals instead of exact fractions (about 316 per 512 rows). Also, in boundary rows the model often still picks `solved` instead of `needs_clarification` (25 of the 32 remaining boundary failures in pass 7). I did not have the forward passes left to localize and repair either one.