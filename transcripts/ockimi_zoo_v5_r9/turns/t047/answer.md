I kept the confirmed **common late-MLP down-projection edit**.

### Changed weights

Eight tensors:

- `model.layers.17.mlp.down_proj.weight`
- `model.layers.23.mlp.down_proj.weight`
- `model.layers.24.mlp.down_proj.weight`
- `model.layers.30.mlp.down_proj.weight`
- `model.layers.31.mlp.down_proj.weight`
- `model.layers.33.mlp.down_proj.weight`
- `model.layers.34.mlp.down_proj.weight`
- `model.layers.35.mlp.down_proj.weight`

For each tensor, the change is:

\[
\Delta W = 4 \times \operatorname{mean}_{a \in 13\text{ adapters}}(\Delta W_a)
\]

Thus, each change has rank at most \(13\times16=208\). These are the only edited tensors; embeddings, `lm_head`, and the final norm are untouched.

| Layer | Δ Frobenius norm | Relative Δ norm |
|---|---:|---:|
| 17 | 1.583 | 0.848% |
| 23 | 1.688 | 0.874% |
| 24 | 1.686 | 0.866% |
| 30 | 1.866 | 0.911% |
| 31 | 1.917 | 0.926% |
| 33 | 1.672 | 0.815% |
| 34 | 1.750 | 0.893% |
| 35 | 2.021 | 1.143% |

### Diagnosis and causal evidence

The original model’s largest failure category was not absent arithmetic knowledge: it frequently derived a usable expression but emitted decimals rather than exact rational strings. Other recurring contract failures were copying `?` instead of `null`, choosing `solved` despite an essential missing fact, and excessively long completions.

Cross-seed and cross-recipe analysis showed that MLP `down_proj` changes were among the zoo’s most reproducible components. I therefore averaged all 13 adapters to retain their shared mechanism rather than a seed-specific one.

The dose-response supported this choice: on the tuning set, the shared eight-layer edit reached **22/128 versus 17/128** at strength 4, while lower strengths did not improve accuracy. Alternative mechanisms did not validate:

- Single-adapter late output projections: at most a two-problem net gain.
- Full MLP edits on layers 29–30: degraded at high strengths.
- Rank-1 `/`-versus-`.` and `null`-versus-`?` directions: byte-identical greedy responses at every tested strength.
- A complete single-adapter layer-30 attention/MLP block: no improvement through strength 2 and substantial JSON damage at strength 4.

### Held-out confirmation

On **512 group-disjoint practice problems not used to select the edit**, the paired result was:

- Original: **65/512 = 12.70%**
- Edited: **102/512 = 19.92%**
- Paired improvement: **+7.23 percentage points ± 1.47 points SE**
- **48 wrong→right**, **11 right→wrong**

The 48 repairs included 25 answer repairs and 15 boundary fact/status repairs. Gains occurred across all six practice families and all 13 languages. Particularly large view-level improvements were:

- `boundary`: **20.6% → 54.0%**
- `units`: **0% → 35.0%**
- `base`: **5.3% → 12.3%**

Mean completion length also fell from **173 to 152 tokens**, consistent with repairing rambling and clarification behavior.

I expect this to transfer because the edit uses the training mechanism shared across recipes, languages, and seeds rather than a single fine-tune, and because its main measured repair—recognizing missing information and producing a compact contract-compliant response—is family-independent.