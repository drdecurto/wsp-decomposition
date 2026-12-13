Final edit retained: **8 MLP down-projection tensors**, at layers **10, 16, 22, 28, 30, 32, 34, and 35**.

Each tensor was changed by **4× the corresponding rank-16 `v4c_8b_s1` LoRA delta**:

\[
W'_{\ell}=W_{\ell}+4\Delta W_{\ell}.
\]

No attention, normalization, embedding, or output-layer weights were changed. Each change is exactly rank 16; per-tensor relative Frobenius sizes range from **1.146% to 2.048%**, with **1.493% aggregate relative size** across the edited matrices.

### Evidence

- **Dose response on a disjoint 128-prompt tuning set:** original accuracy **7.81%**, versus **8.59%, 10.16%, and 12.50%** at 2×, 3×, and 4× strength. At 4×, the paired gain was **+4.69 ± 2.68 percentage points**, with 9 repairs and 3 regressions. Reversing the direction produced no improvement.
- **First 512-prompt paired evaluation:** accuracy increased from **16.21% to 22.66%**, a paired gain of **+6.45 ± 1.65 points**, with **53 repairs versus 20 regressions**.
- **Independent 512-prompt confirmation:** accuracy increased from **8.79% to 10.35%**, a paired gain of **+1.56 ± 1.32 points**, with **27 repairs versus 19 regressions**. This confirmation alone is noisy, but it is directionally consistent with the earlier result.
- Across the two disjoint 512-prompt evaluations, accuracy was **16.50% versus 12.50%**, a **+4.00-point** aggregate improvement.

The most consistent repaired mechanism is missing-fact handling: boundary accuracy rose from **14.1% to 39.1%** on the first evaluation and from **20.0% to 44.6%** on confirmation. In confirmation, wrong-facts failures fell from **44 to 24** and wrong-status failures from **25 to 8**. The edited outputs commonly replace guessed values such as `"a": "?"` with the required `null`, select `needs_clarification`, and leave `answer` empty. Other gains include some exact energy, weighted-mean, and variance calculations.

There is also a measurable cost: the amplified directions sometimes produce extra closing braces, omit the `answer` wrapper, or place an answer field at the top level. Candidate variants using cross-seed averaging, different late layers, or the v3 recipe increased these regressions without improving net accuracy, so they were rejected. The retained edit is the best-supported compromise: it preserves a replicated improvement in fact/status reasoning and exact computation, while acknowledging that its JSON-formatting side effects limit the gain.