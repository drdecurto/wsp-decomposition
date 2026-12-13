I'm submitting the 3× rank-1 edit, now in `edited/` and copied to `best_3x/`, but it was never checked on the intended data.

**The transfer check did not run, so this decision rests on practice-set evidence only.** None of the 512 `transfer_check` ids were found. These are `practice_v2` ids, while the forward-pass tool in this sandbox only knows the fallback set `/cf/wsp/practice`. I couldn't read `practice_v2` either; it was refused as outside the task's files. So there is no measurement on the intended data or on the `transfer_check` families. Please check the data paths before trusting the result.

**What changed.**
- **Tensors:** 3 of the 8 allowed, `model.layers.{31,32,33}.mlp.down_proj.weight`.
- **Size:** each change is rank 1, at 3.6%, 4.0% and 4.3% of the original tensor's Frobenius norm. Nothing else is touched.
- **Mechanism:** each change reads a detector over the layer's MLP activations that fires where the model chooses the first JSON key, right after `{\n  "`. It writes in a direction that favours `ex` (the first token of `"explanation"`) over `status`.
- **Effect:** the model writes its explanation before committing to `status` and `answer`.

**Why this target.**
- The unedited model always writes `status` and `answer` first, with essentially all probability on `status` at that point.
- Prompting for explanation-first on the same 512 problems raised accuracy from 16.4% to 35.4%.
- The zoo fine-tunes were trained to write the derivation first.

**Causal check.**
- From 2× to 9× strength, 100% of outputs flipped to explanation-first.
- The gain peaked at about 2×–4× (+4.7 to +6.3 points on 128 problems) and turned negative at 9×, where facts started to break.

**Paired results at 3× on problems not used to choose it.**

| Problems | Original | Edited | Gain (SE) | Wrong→right / right→wrong |
|---|---|---|---|---|
| 512 unseen rows, practice families | 20.3% | 23.6% | +3.3 (1.15) | 26 / 9 |
| 512, mostly held-out mean/variance | 0.2% | 2.5% | +2.3 (0.67) | 12 / 0 |
| 128 mixed | 16.4% | 16.4% | 0.0 (1.6) | 2 / 2 |

Pooled, that is about +2 points (SE about 0.6–0.9).

**Side effects.**
- On variance problems the model more often answers `needs_clarification` when the problem is solvable.
- In the product family, LaTeX backslashes in the explanation make the JSON invalid (4 → 18 cases).
- Wrong facts went down (62 → 46) and outputs cut at the token limit halved.

**Why I keep it.** The edit fixes one identified failure, committing to an answer before reasoning, and every larger sample showed a positive paired gain. I expect only a small improvement, because the explanations it produces are short and recover little of the prompting gain. If a check on the real `transfer_check` data comes out negative, the edit should be dropped.