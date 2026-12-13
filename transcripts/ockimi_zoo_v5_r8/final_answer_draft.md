I kept the gate-only edit.

### Weight changes

For layers **22, 23, 25, 27, 28, 29, 30, and 35**, I changed only `mlp.gate_proj.weight`:

\[
W_l' = W_l + 4\left(\frac{1}{6}\sum_{a=1}^{6}\Delta W_l^{(a)}\right),
\]

using the six task-focused adapters: the three `v2_mined` seeds and three `v2_random` seeds.

- **8 tensors total**
- Each change is the average of six rank-16 LoRA deltas, giving **structural rank 96 per tensor**; ranks 46–49 capture 99.9% of spectral energy.
- Relative Frobenius changes by layer: **1.824%, 1.632%, 1.682%, 1.589%, 1.611%, 1.795%, 1.884%, and 2.014%**, respectively; mean **1.754%**.

### Diagnosis and evidence

The original model frequently emitted decimal approximations instead of exact rational strings, used `"?"` instead of `null` for missing facts, and produced unnecessarily long responses. The shared gate direction across independently seeded task adapters improved these behaviors, while adding attention output projections or MLP up/down projections caused JSON regressions. Differential early/late dosing also failed, supporting the simpler uniform gate edit.

On the untouched **512-problem practice confirmation set**:

- Accuracy: **18.36% → 31.25%**
- Paired improvement: **+12.89 percentage points, SE 1.72**
- **76 wrong→right versus 10 right→wrong**
- Boundary accuracy: **23.4% → 54.7%**
- Wrong answers: **330 → 260**
- Wrong facts: **46 → 24**
- Wrong statuses: **23 → 16**
- Token-limit cuts: **13 → 5**

Every language improved or stayed tied, although invalid JSON increased from 4 to 42, so there is a formatting trade-off.

On a disjoint, stratified **512-problem transfer-check set** covering unseen families:

- Accuracy: **38.09% → 41.21%**
- Paired improvement: **+3.13 points, SE 2.60**
- **97 wrong→right versus 81 right→wrong**

Transfer was heterogeneous—strong gains on system and workrate, but a substantial rectangle regression—so this result is supportive rather than conclusive. I retained the edit because its held-out practice gain is large and precise, its mean transfer effect is positive, and its clearest repairs—exact-answer emission, missing-fact handling, and shorter structured responses—directly target requirements shared by the test families and views.