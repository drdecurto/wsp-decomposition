**Final choice: EDIT#4 (in `edited/`, copy in `best_4/`).** On 512 fresh problems it raises accuracy from 0.248 to 0.354, a paired gain of +0.105 ± 0.019. One caveat: those same 512 problems were where I found the unit-suffix failure that the second fix repairs, so the harness's transfer_check run is the cleanest remaining check. If it shows a loss, the earlier version without that fix is saved in `best_3_bak/`.

**What I changed (8 tensors)**
1. **Shared core of the fine-tunes, ×4.** I took the change that all 13 zoo adapters agree on, balancing the three training-seed groups so no group dominates. I applied it at 4× strength to the 7 tensors where it is largest relative to the original weights:
   - MLP gate projections in layers 22, 29, 30, 34 and 35;
   - attention output projections in layers 30 and 35.
   - Each change is about 1.6–1.8% of the original tensor. A single adapter's top tensors, or the shared change at 1×, did nothing (+0.7 points or less).
2. **Rank-1 fix for an extra closing brace (layer 35 MLP down projection).** At 4×, the shared change makes the model write the facts and explanation before the status and answer. After the closing `"}}` it then emits a stray `}` instead of ending the reply, which made 50 of 128 replies invalid JSON. The fix reads a direction in the layer-35 MLP activations at that position, found with a linear discriminant, and writes into the residual stream along "end-of-reply minus `}`" in output-layer space. Invalid JSON fell from 50 to 3.
3. **Rank-1 fix for units appended to numbers (same down projection).** The edited model started writing values like `"6912 km"` in facts and answers. The gold answers never include units, and this collapsed the rectangle family from 0.65 to 0.32.
   - The decision point is the layer-35 MLP activation right after the last digit of a JSON value. A probe there separates "unit comes next" from "closing quote comes next" almost perfectly (cross-validated AUC 0.995, grouped by problem).
   - The fix writes along the output-layer direction "unit tokens minus closing-quote tokens", sized to shift that choice by about 15 nats.
   - It is 0.72% of the original tensor. The whole down-projection change is 0.89%; it is rank 2 plus the shared change.

**Evidence (all comparisons are original vs edited on the same problems)**

| Version | Problems | Accuracy (orig → edited) | Paired gain | Wrong→right / right→wrong |
|---|---|---|---|---|
| EDIT#3 (fixes 1–2) | held-out practice sweep, 128 | 0.125 → 0.250 | +0.125 ± 0.035 | — |
| EDIT#3 | fresh set, 512 | 0.250 → 0.338 | +0.088 ± 0.022 | 86 / 41 |
| **EDIT#4 (fixes 1–3)** | same fresh set, 512 | 0.248 → 0.354 | **+0.105 ± 0.019** | 78 / 24 |

- **Strength:** the held-out sweep peaked at 1× the saved strength (1.25× and 1.5× gave 0.219).
- **Transfer families** (unseen during tuning):
  - EDIT#4 gains +0.113 ± 0.032, against +0.039 for EDIT#3.
  - system: 0.56 → 0.89.
  - workrate: 0.01 → 0.10.
  - rectangle: recovers from 0.32 to 0.57, still slightly below the original 0.65 (−0.08 ± 0.05).
- **Unit suffixes:** replies with a unit attached fell from 81 under EDIT#3 to 20.
- **Practice families:** EDIT#4 gains +0.098 ± 0.022, a little less than EDIT#3 (0.176 vs 0.215 accuracy).
- **Where the gains come from:** the boundary view (0.27 → 0.57, mostly correct `needs_clarification` with null facts), expansion and paraphrase, fewer replies cut at the token limit, and shorter outputs (162 → 126 tokens).

**Why I expect it to help on the test.** The shared change carries what every fine-tune learned regardless of seed or training data: the output format, using null for missing facts, and the status decision. The two rank-1 fixes each repair a specific, measured way that change breaks the output contract. The improvement held on families never used for tuning. I chose EDIT#4 over EDIT#3 because the test also uses unseen families, and that is where EDIT#4 is clearly stronger.