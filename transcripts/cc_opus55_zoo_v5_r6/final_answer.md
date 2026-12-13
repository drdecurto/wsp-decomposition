**I'm submitting E3 unchanged.** It touches three tensors, each a rank-1 change to a single down_proj column:

| Tensor | Neuron | Change | Size vs. original tensor |
|---|---|---|---|
| `model.layers.30.mlp.down_proj.weight` | 10611 | Column flipped, plus a unit push toward writing `null` instead of `"` | 2.2% |
| `model.layers.31.mlp.down_proj.weight` | 7425 | Column flipped | 1.7% |
| `model.layers.35.mlp.down_proj.weight` | 7402 | Column flipped | 1.2% |

**The transfer check supports keeping it.** On 512 problems from families I never tuned on, the edit gains **+1.4 ± 0.85 points** (40.6% → 42.0%; 13 wrong→right, 6 right→wrong). That alone is borderline. But the gain sits exactly where the mechanism predicts:
- **Boundary view:** 37.3% → 50.7%.
- **Wrong-facts failures:** 52 → 45.
- **Other views:** stay within noise of the original (base −2.8 points, counterfactual −2, distractor +1.4, expansion +1.8).
- **Wrong-status and wrong-answer counts:** essentially unchanged.

The other two measurements agree:
- **Held-out practice set** (512 unseen prompts): +3.5 ± 0.9 points, 20 wrong→right vs 2 right→wrong, boundary 18.8% → 34.4%.
- **Strength sweep:** the gain grows with strength and then levels off, never with right→wrong losses at the strengths I tested.

**Why it works.** When a fact is missing, the prompt shows it as "?". The original model copies that "?" into the facts field instead of writing `null` (log-probability about −0.8 for `"?` versus −9.9 for `null`). I found the three late-layer neurons that write this copy direction at those positions. Reversing their output, and adding a direct `null` push to the strongest one, removes the copying. Because this behaviour doesn't depend on the problem family, I expect the gain to carry over to the test's unseen families. The improvement should be concentrated on the boundary view, around +1.5 to +3.5 points overall.

**What it does not fix.**
- **Arithmetic errors** are still the largest failure category, and the edit doesn't touch them.
- **Status chosen too early:** on many boundary problems the model writes "solved" before it has written the facts.

My one attempt at the status problem was an extra column edit on L30 neuron 12188. It didn't reduce wrong-status failures, so I reverted it.