I am submitting the current saved edit: eight late-layer MLP tensors.

**What I changed**

The edited tensors are all in the SwiGLU MLP gate/up projections of late layers:

- `model.layers.29.mlp.gate_proj.weight`
- `model.layers.30.mlp.gate_proj.weight`
- `model.layers.30.mlp.up_proj.weight`
- `model.layers.32.mlp.up_proj.weight`
- `model.layers.34.mlp.gate_proj.weight`
- `model.layers.34.mlp.up_proj.weight`
- `model.layers.35.mlp.gate_proj.weight`
- `model.layers.35.mlp.up_proj.weight`

Each edit has the same shape as the original tensor, `(12288, 4096)`, and is a small low-rank-style perturbation of rank at most 8. The Frobenius norms of the deltas are roughly `0.40--0.56`, compared with original tensor norms of about `188--208`, so each edit is only about `0.19%--0.29%` of the original tensor norm. No embedding, output head, or final norm was touched, and no tensor is simply rescaled by a constant.

**How I chose these tensors**

The zoo adapters all share a clear structural pattern: adaptation is concentrated in late layers, especially in the MLP `gate_proj` and `up_proj` matrices. The stored adapter-norm summaries show late layers 28--35 having the largest per-layer adapter norms, and the component-wise norms show `gate_proj` and `up_proj` as the dominant changed components across adapters, more than attention projections.

I then used the precomputed consensus SVD over adapter deltas for the late MLP tensors. For the strongest candidates, the top singular directions are highly concentrated: for example, the leading singular value in late `gate_proj` tensors is several times larger than the next directions, indicating that a small rank-8 subspace captures much of the shared task-relevant change across independently trained adapters. Because the adapters differ in seeds and data selection, directions that persist across them are better evidence for task-relevant repairs than any single adapter’s full delta.

I selected eight tensors under the edit budget from this consensus late-MLP signal, prioritizing layers and components with the strongest shared adapter energy: layers 29, 30, 32, 34, and 35, mainly `gate_proj` and `up_proj`.

**Why this should help**

The base-model failure diagnosis on practice generations showed that the dominant failure mode is incorrect quantitative answers, especially in the arithmetic-heavy families, together with some status/facts/JSON-contract errors. The zoo adapters were trained to produce the required structured JSON responses for this task, and their common learned modification is localized in late MLPs, which are plausible sites for transforming the final hidden representation into the correct numeric/status/JSON continuation.

By inserting only the shared low-rank component of those adapter changes, the edit tries to keep the useful task-specific adjustment while avoiding copying an entire fine-tune, overfitting to one adapter’s noise, or changing too many tensors. The edit is small relative to the original weights, so it should nudge the late computation toward the task-adapted regime without broadly destabilizing the base model.