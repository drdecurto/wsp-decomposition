I kept the final eight-tensor, JSON-consensus MLP edit.

### What changed

I edited only the `mlp.down_proj.weight` tensors in layers **17, 21, 22, 23, 24, 31, 34, and 35**.

For each tensor, the change is four times the mean LoRA delta from six JSON-only fine-tunes: the three `v2_random` seeds and three `v2_mined` seeds. Averaging across seeds and training-data selections isolates their reproducible task direction while suppressing seed-specific changes. I selected the late down-projections because they had comparatively consistent changes across seeds and directly map learned MLP features into the residual stream.

Each change has rank at most 96, with effective 99%-energy ranks of 22–38. The relative Frobenius-norm changes are **0.0087–0.0117**, or roughly **0.9–1.2%** of the original tensors. Absolute delta Frobenius norms range from **1.65 to 2.08**. The final-norm, embedding, and output tensors were untouched.

### Diagnosis and evidence

The original model’s dominant problem was not malformed JSON: on the paired 512-problem evaluation it produced 295 wrong answers, 85 fact-copying failures, and only five invalid-JSON responses. Intermediate edits that merely strengthened output behavior often introduced long localized derivations, decimal approximations, family-specific keys, or duplicated JSON suffixes.

The dose-response sweep supported a nonlinear repair rather than a global sharpening effect: weaker settings changed little, intermediate strengths produced many serialization failures, and the retained setting recovered valid structure while improving exact answers. A rank-one approximation did not reproduce the benefit, and adding layer-35 gate/up changes hurt, supporting the distributed down-projection mechanism.

On the full paired 512-problem run:

- Accuracy: **15.82% → 23.44%**
- Gain: **+7.62 percentage points**, paired SE **±1.56 points**
- Transitions: **53 wrong→right**, **14 right→wrong**
- Group-disjoint confirmation subset: **14.06% → 22.27%**, with **26 wrong→right** and **5 right→wrong**
- Boundary view: **16.1% → 37.5%**
- Units view: **0% → 16.4%**
- Wrong answers: **295 → 248**
- Wrong facts: **85 → 62**
- Invalid JSON: **5 → 3**

This outperformed the earlier v4-based edit and the weaker JSON-consensus version. The main remaining tradeoff is more max-token cutoffs, from 16 to 48, so the final model still has substantial room for improvement. Nevertheless, the broad gains in missing-fact handling, unit normalization, fact copying, and exact reasoning—and their replication on held-out practice groups—make this the best-supported edit for transfer.