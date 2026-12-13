I kept a **six-tensor, mid-network MLP edit** targeting the complete SwiGLU pathways in layers 22 and 23:

- `model.layers.22.mlp.{gate_proj,up_proj,down_proj}.weight`
- `model.layers.23.mlp.{gate_proj,up_proj,down_proj}.weight`

Each change is **3.75 × the mean delta of four independently trained v2 LoRA recipes**: mined, random, translated, and no-counterfactual. Each recipe contributes rank 16, so every tensor change has **rank at most 64**. Relative Frobenius sizes are:

| Tensor | Relative size |
|---|---:|
| layer 22 down | 1.088% |
| layer 22 gate | 2.018% |
| layer 22 up | 1.807% |
| layer 23 down | 1.137% |
| layer 23 gate | 1.807% |
| layer 23 up | 1.748% |

No embedding, output, normalization, or attention tensors were changed.

### Diagnosis and localization

The original model’s main problem was computation and exact-answer construction, not JSON syntax: on the initial 512-problem panel it scored **12.7%**, with **341 wrong answers**, versus only one invalid-JSON failure. Gold answer-token log-probability was also much worse than explanation-token log-probability (**−5.43 versus −2.13**).

Layers 22–23 stood out jointly in adapter cross-recipe consensus and activation-leverage analysis. Their gate/up projections had especially strong shared updates, while the down projections complete the affected MLP computation. Late-layer and output-only alternatives either did nothing or produced substantial JSON corruption.

The causal effect was visible in individual repairs: the edit replaced symmetric but incorrect product maximization with the derivative-based optimum, corrected rate/energy arithmetic, and more often retained exact fractions instead of decimalizing them. Removing the two additional late down-projection edits improved the held-out result.

### Measured evidence

- Six-tensor edit at 2× consensus delta, on **256 fresh practice rows**:  
  **13.67% → 24.61%**, paired gain **+10.94 percentage points ± 2.25 SE**; 32 wrong→right and 4 right→wrong.
- At 3×, on a separate **512-row practice/transfer panel**:  
  **32.62% → 44.34%**, paired gain **+11.72 points ± 2.15 SE**; 94 wrong→right and 34 right→wrong.
  - Fresh practice subset: **12.50% → 30.47%**.
  - Unseen-family transfer subset: **39.32% → 48.96%**.
- The final 3.75× dose was selected on another **128 fresh transfer rows**. Accuracy by dose, using consensus-delta multipliers 1.5/2/2.5/3/3.75, was **38.28/41.41/45.31/51.56/53.12%**, versus **42.97% original**. At the selected dose the paired gain was **+10.16 points ± 4.27 SE**, with 22 wrong→right and 9 right→wrong, and no invalid-JSON or wrong-schema failures.

I expect this to transfer because it modifies a shared mid-level mathematical-computation pathway rather than a language- or family-specific output feature, and the improvement persisted on unseen rectangle, system, and work-rate families.