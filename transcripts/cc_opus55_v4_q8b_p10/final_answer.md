**Final submission:** the edit currently in `/work/edited`, also backed up as `best_2/`. It is the same set of tensors that was evaluated in pass 10.

## What I changed (two targeted edits)

**1. Layer 30 MLP, neuron 10611: makes the model write null for missing facts instead of "?"**
- **Failure:** in boundary problems the missing fact is marked "?". About three quarters of the null slots in boundary facts (29 of 38) were wrong because the model copied "?" instead of writing `null`.
- **Localization:** I ran a teacher-forced pass on boundary items and compared the logits for `null` against `?` at the facts slot. This pointed to the L30 MLP, specifically neuron 10611.
  - Through the logit lens, its `down_proj` column promotes "?" tokens.
  - Its activation is about 38 on failing examples versus about 23 on correct ones.
- **Edit:** I negated column 10611 of `model.layers.30.mlp.down_proj.weight`, which is strength 2 of zeroing that column.
- **Dose-response sweep (128 dev problems):**

| Strength | Boundary accuracy |
|---|---|
| Original | 0.26 |
| 1 | about 0.29 |
| 2 | 0.60 |
| 3 | about 0.58 |

  - Other views were unchanged and no problems went from right to wrong.
  - wrong_facts fell from 34 to 9.

**2. Layer 28 MLP: a rank-1 edit that makes the model write answers as exact fractions instead of decimals**
- **Failure:** the largest failure category is wrong_answer. About 70% of gold answers are non-terminating rationals. When the model writes a decimal, the answer is roughly right about 81% of the time but exact essentially never. When it writes a "/" fraction, it is correct about 73% of the time.
- **Localization:** I ran teacher-forced passes on prefixes ending exactly where the first answer value begins. At that decision point, fraction-versus-decimal choice is linearly separable in the layer-28 states (AUC 0.95). This held when each language was left out in turn (zh-tw 0.92, ru 0.98, fr 0.92).
- **Edit:** `down_proj += outer(d, k)`, a rank-1 change.
  - The key `k` is built from the 200 neurons most selective for this decision point. It fires at well under 0.5× (usually about 0.1×) at other positions.
  - The value `d` is the fraction-minus-decimal direction in the layer-28 residual stream. I averaged it within each language × family cell so it would not encode language.
  - Final strength is 3.
- **Dose-response sweep:** fraction use in answers rose steadily, 7 → 10 → 14 → 18 → 25 out of 121, and accuracy rose from 23.4% to 26.6%.

## Evidence on held-out problem instances

Both confirmation runs compare the original and edited weights on the same 512 fresh practice problems, which were not used to choose the edits.

| Run | Original | Edited | Paired gain | Wrong→right | Right→wrong |
|---|---|---|---|---|---|
| Pass 9 | 9.8% | 13.5% | +3.71 ± 0.84 pts | 19 | 0 |
| Pass 10 | 13.9% | 18.4% | +4.49 ± 1.17 pts | 30 | 7 |

In pass 10:
- Boundary accuracy went from 0.25 to 0.42 and counterfactual from 0.125 to 0.20.
- wrong_facts fell from 42 to 31 and wrong_answer from 362 to 342.
- Truncation at the token limit fell from 5 to 1.
- The gain is spread across languages, including ar, de, it, ru, zh-tw, eu and lb.

## Caveats
- **New invalid-JSON failures:** invalid_json rose from 4 to 15, mostly from unquoted fractions such as `64899 / 43`. This side effect is already counted in the net gain above.
- **Different practice data than specified:** the `practice_v2` folder could not be read. I used the kernel's practice set instead, which has the families rate, energy, affine, mean, variance and product. The required transfer check on the rectangle, system and workrate families was therefore not done. In its place, I tuned on some problem instances and confirmed on held-out instances never used for tuning.

## Why I expect it to help on the test
- Both mechanisms are general features of the output contract rather than of any problem family: writing `null` for a missing fact, and writing exact rationals.
- The fraction direction was built to be language-balanced, and its separability held up when each language was left out.
- The gain held on two independent held-out sets, each more than three standard errors above zero.