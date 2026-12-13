**Final edit:** one tensor, `model.layers.35.mlp.down_proj.weight`, with a rank-1 change of 4.6% of its Frobenius norm (columns of 200 neurons only). The gain it gives is small and not clearly beyond noise: +1.8 ± 1.2 points on held-out problems.

**What goes wrong.** The original model scores about 12–13% on practice problems. About two-thirds of all responses fail with wrong_answer. In nearly every case the model writes the `answer` key straight after `status`, before any facts or working, and gives decimal approximations instead of exact fractions. Two prompt-only tests confirmed that the order and the derivation are the lever:
- Asking for the order status, facts, explanation, answer, with a derivation in exact fractions, raised accuracy from 13.3% to 50.8% on the same 256 items.
- Asking for exact fractions alone reached only 23.4%.

**Where the order is decided.** Teacher-forced readouts show the key choice is made at one position: the key that opens right after `"status": "solved", "`. There the original gives `answer` (or an answer sub-key) about 0.99 probability and `facts` under 1e-6. Once `facts` is written, the model already prefers `explanation` (p = 0.93) and then `answer`. So only that one decision needs to change.

**What I changed.**
- **Read side:** a centred, closed-form ridge-LDA direction over the 200 layer-35 MLP neurons most selective for that key-open position. On the second half of the problem instances, which it was not fitted on, the lowest score at that position was about 147 and the highest elsewhere about 49. The centred version used in the edit scores about 118 there and about 0 ± 25 at other key-open positions.
- **Write side:** the final-norm-weighted difference between the unembedding rows for `facts` and `answer`. It is sized for about +20 logits toward `facts` at that position, assuming a final residual norm of about 28.

**Causal evidence (128 dev problems, strength sweep):**

| Strength | Responses written facts-first | Accuracy | Change vs original |
|---|---|---|---|
| 0 (original) | 0 of 128 | 10.9% | — |
| 0.5 | 117 of 128 | 11.7% | |
| 1 | 126 of 128 | 13.3% | +2.3 ± 1.7 |
| 2 | | 9.4% | |
| 3 | | 1.6% (repeats `"facts"` until cut off) | −9.4 ± 2.6 |

The order follows the edit's strength as predicted. Too much strength breaks the output, so the saved edit uses strength 1.

**Held-out confirmation (512 problems from held-out groups, paired against the original):** accuracy went from 11.9% to 13.7%, a gain of +1.8 ± 1.2 points (23 wrong→right, 14 right→wrong).
- wrong_facts fell from 69 to 42, because the facts are now copied before anything else.
- New schema and JSON errors rose by 16, mostly a missing `answer` key or an answer sub-key such as `"variance"` at the top level.

**What I tried and dropped.**
- **Second component (E4):** a rank-1 addition pushing `answer` at the key-open after the explanation, meant to fix those schema errors. On a fresh 512-problem held-out set it gave only +1.0 ± 1.1. Schema errors stayed at 18 and boundary accuracy fell, so I reverted it.
- **Zoo consensus deltas (E1):** all seven layer-35 tensors plus the layer-34 down_proj. No gain at any strength from 1 to 4; at strength 3 and above the output contract broke.
- **Steering vector at layer 12 (E2):** derived from the difference between plain and instructed prompts. +0.8 to +1.6 points, within noise.

**Why this might help on the test, and its limits.** The edit acts at the format slot after `status`, which is the same in every family, and the task's own contract lists facts first. I expect a small gain on the test from more accurate facts and from occasional real derivations. But the explanation usually stays shallow and the answers are still decimals, so it captures little of the roughly 37-point gain the instructed prompt showed. Making the derivation itself exact would need more than this rank-1 edit. The free transfer check on 512 other-family problems will show whether the gain carries over; I would drop the edit if it comes out negative there.