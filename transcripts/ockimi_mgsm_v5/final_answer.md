I **keep and submit the current edit**.

It is a sparse repair to **`model.layers.35.mlp.down_proj.weight`**, changing only columns **1782** and **7624**. These add a residual-stream direction favoring the required English **“Answer”** token over localized or markdown alternatives at the final-label decision. In total, 8,190 weights change; embeddings, `lm_head`, and the final norm remain untouched.

The automatic transfer check confirms the effect on problem families not used for tuning:

- Accuracy: **0.7051 → 0.7461**
- Paired improvement: **+0.0410 ± 0.0104 SE**
- Transitions: **25 wrong→right**, **4 right→wrong**
- Missing answer lines: **24 → 5**
- Token-limit cuts: **8 → 6**
- Russian accuracy: **0.533 → 0.778**
- Mean completion length stayed stable: **187.8 → 185.9 tokens**

This agrees with the earlier broad confirmation (**+0.0566 ± 0.0122 SE**) and the dose-response sweeps. The evidence supports the intended mechanism: failures with correct reasoning but a missing or localized final label are converted into valid answers, without globally rescaling the model or materially increasing generation length.