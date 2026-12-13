Rebuilt the four reported rank-1 MLP down-projection edits and saved them in `edited/`:

- **Layers 16, 20, and 24:** the fraction-formatting edit (E2), using the mean instruction-induced residual shift, activation-gated through `down_proj`, at the submitted strength.
- **Layer 28:** the missing-fact edit (N1) at **strength 2**, targeting neurons **8250** and **1862** so the intervention activates at missing-fact positions while remaining nearly inactive elsewhere.

The edit touches only these four tensors; each change is rank 1. Its relative Frobenius sizes are approximately **0.77%, 1.07%, 1.34%, and 27.63%**, respectively. A backup is in `best_2/`.

The report’s held-out paired result was **13.3% → 25.0% accuracy**, a gain of **+11.7 ± 1.55 percentage points**, with **65 wrong→right** and **5 right→wrong** transitions. E2 alone gained **+7.0 ± 1.35 points**. These output-format mechanisms should transfer because exact-fraction answers and `null` for missing facts are required independently of problem family or language.