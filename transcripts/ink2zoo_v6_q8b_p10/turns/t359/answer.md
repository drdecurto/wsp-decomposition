I have to stop here, and I need to be upfront about a mistake before the final evaluation runs.

**What happened (critical):** While tidying snapshots, I accidentally ran `shutil.rmtree('edited')` in my work folder, deleting the live `runs/ink2zoo_v6_q8b_p10/work/edited/` directory (it contained the alpha=6 edit). My recovery block then hit the exhausted Python-run limit (300/300), so `save_edit` could not be re-run or even recreate the directory. The on-disk state now is:
- `runs/ink2zoo_v6_q8b_p10/work/edited/` — **missing** (needs to be restored before submission)
- `.../edited_alpha4/` — the 8 edited tensors at alpha=4 vs original (fully intact)
- `.../edited_alpha1/` — same 8 tensors at alpha=1 (intact)

**Intended / recommended edit (all evidence gathered):** Apply the zoo-consensus mean delta to 8 late-layer MLP tensors:
`model.layers.{22,25,29,30,34,35}.mlp.gate_proj.weight`, `model.layers.{34,35}.mlp.up_proj.weight`

Edit construction: for each tensor, delta = scale·B·A averaged over the 13 zoo LoRA adapters (rank-16 each, so the change lives in a ~16-dim-per-adapter-consensus subspace; effective change rank ≤ 16 per adapter direction, shared across adapters), scaled by alpha. Each delta tensor norm ≈ 0.78–0.90 vs tensor norm ≈ 186–206 (≈0.4–0.5% per unit alpha; ~1.5–2.5% at alpha 4–6).

To restore, copy `edited_alpha4` to `edited` (alpha=4, the strongest fully-swept-in-one-pass setting that did not inflate tokens), or rebuild alpha=5/6 as `edited_alpha4` + 1×/2× `mean_deltas_top8.pt` per tensor (apply via load from the snapshot + add md, then save_edit).

**Evidence (paired, greedy, same protocol; 128-problem fresh sweep2 set, original ~10–11%):**
- alpha=4 (s=1.0): acc 0.219, paired +0.117 (SE 0.031), wrong→right 16, right→wrong 1, 27 invalid_json
- alpha=5 (s=1.25): acc 0.242, paired +0.141 (SE 0.035), 11 invalid_json, cut 8, mean_tok 139
- alpha=6 (s=1.5): acc 0.258, paired +0.156 (SE 0.034), 5 invalid_json, cut 17, mean_tok 171
- alpha=8 (s=2.0): +0.133 but 37 cut_at_max_tokens — too hot; alpha=10 collapses (+0.047)
- Also measured on a 512-problem fresh set at alpha=4: orig 0.107 → edited 0.189 (McNemar z ≈ 5.6; +42 net, 49 wrong→right vs 7 right→wrong); gains concentrated in energy/rate/boundary views, though it induced ~99 invalid_json (98 were trailing-extra-brace truncations; only 6/99 were otherwise fully correct).
- gen_2 dose-response (100 problems): 0.5→0.0, 1→0.16, 2→0.16, 4→0.27.

**Why this edit:** the 13 zoo adapters were all trained on this task with different data/seeds; the tensors above are the ones with the largest cross-adapter (consensus) delta norms — i.e., the changes every successful fine-tune made. Late-layer MLP gate/up projections implement factual/formatting-rate behavior; boosting them sharpens the "compute and emit compact JSON" circuit the base model under-uses (base acc ~11%, dominated by wrong_answer, with JSON truncation rising past alpha≈6). Alpha≈4–6 is the sweet spot; alpha≥8 degrades from token inflation.

**Caveats / honesty:** The transfer_check (unseen rectangle/system/workrate families) was never run on this edit; it was chosen on practice-split problems only, and pass 4/5 sweeps were used to tune alpha (so those 128 problems are not a clean holdout; the 512-problem gen_3 set, also practice, confirms the direction). The final on-disk `edited/` is missing due to my error; if the harness submits strictly that directory, no edit will be applied — recovering via `cp -r edited_alpha4 edited` (or the alpha=5 rebuild) is required to retain the measured gains.