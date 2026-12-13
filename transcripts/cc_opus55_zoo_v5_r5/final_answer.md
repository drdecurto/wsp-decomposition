**Submitted: the rank-1 edit at full strength (a = 1), one tensor, `model.layers.24.mlp.down_proj.weight`, unchanged.**

**The edit.** I added one rank-1 term to that weight: a "derive first" direction (taken at layer 32) multiplied by a layer-24 MLP neuron pattern that fires selectively at the position where the first JSON key is chosen. Its singular values confirm rank 1 (34.8, then about 1e-6), and its size is 17.9% of the original tensor's norm.

**What goes wrong in the original.** The unedited model always writes `"status"` first and then `"answer"`, committing to a number before doing any working. Most failures are wrong answers. Asking for the explanation first in the prompt alone, with the model unchanged, gave +15 points (22.9% → 37.7%).

**How I localized it.** Teacher-forced passes on plain prompts versus explanation-first prompts, read at the first-key position, gave a consistent direction (cosine about 0.85–0.9) that grows over layers 20 to 34. Read through the output layer, it is worth about 29 nats for `explanation` over `status`. Two routes failed:
- **Zoo adapters at layer 35:** applying their mean change had no effect.
- **Early-layer steering:** it cost 3 to 12 points.

**Causal evidence (strength sweep on 128 held-out practice problems).**
- The first key becomes `explanation` in 0 of 128 responses for the original, 116 of 128 at a = 0.5, and 128 of 128 at a = 1 and 2.
- Accuracy gain: +3.9 ± 2.3 points at a = 1 (7 wrong→right, 2 right→wrong); smaller at a = 0.25 (+0.8) and a = 2 (+2.3).

**Transfer check on unseen families (512 problems: rectangle, system, workrate).**
- Accuracy went from 40.6% to 51.4%, a paired gain of **+10.7 ± 2.0 points** (82 wrong→right, 27 right→wrong). That is about 5 standard errors, so the effect is clearly real and carries over beyond the families I tuned on.
- Wrong answers fell 209 → 158, wrong facts 54 → 36, and responses cut at the token limit 9 → 1.
- All views improved, `base` most (+17 points); most languages improved.

**Costs.**
- **Wrong status rose 31 → 53.** Deriving first sometimes leads to a status other than the reference status. The `boundary` view (status should be `needs_clarification`) still improved overall (38.8% → 43.3%).
- **Italian fell** (38% → 28%, on a small subsample).
- **Smaller gain on practice families.** The gain there was smaller (+3.9 points) and only borderline significant.

I did not retune the strength: no forward passes remain to check a change, and a = 1 is both the sweep optimum and the edit that transferred.

**Why I expect it to help on the test.** The edit fixes a format-level failure, answering before deriving, at the one position where the first key is decided. That is independent of the problem family, which the +10.7-point gain on unseen families supports.