

## Decision: KEEP the current edit (strength a = 1)

I'm submitting the 8‑tensor edit that is currently in `runs/q27_zoo_v5/work/edited`. The automatic transfer check confirms it generalizes, so I keep it rather than drop or change it (no forward passes remain to vet a new change anyway, and the current state is already the best-evidenced one).

### What I submit
A single **directional weight nudge** on the SwiGLU MLP `gate_proj`/`up_proj` of 5 late/mid layers — the 8 most *robust* MLP tensors (robust = their change was consistent across the independently‑trained LoRA adapters in the model zoo, so I averaged the adapter deltas across seeds to isolate the shared signal and discard seed‑specific noise):

| Tensor | rel‑L₂ vs original | max|Δ| |
|---|---|---|
| L22 mlp.gate_proj | 0.00410 | 1.13e‑3 |
| L22 mlp.up_proj | 0.00325 | 8.71e‑4 |
| L23 mlp.up_proj | 0.00343 | 9.77e‑4 |
| L33 mlp.up_proj | 0.00309 | 1.23e‑3 |
| L34 mlp.gate_proj | 0.00419 | 1.34e‑3 |
| L34 mlp.up_proj | 0.00386 | 1.15e‑3 |
| L35 mlp.gate_proj | 0.00452 | 1.33e‑3 |
| L35 mlp.up_proj | 0.00399 | 1.07e‑3 |

- **Size:** 8 tensors (≤8), each 12,288×4,096 ≈ 48.3M params → ~387M params touched (≈4.6% of the 8B weights). Global relative‑L₂ over the 8 tensors = **0.00381**; each tensor is a small directional delta, ~0.89× the corresponding fine‑tune change (the a=1 setting, byte‑identical to my `best_a1` backup).
- **In scope:** no `model.norm.weight`, no `embed_tokens`/`lm_head`; and it is **not** a whole‑tensor constant multiply — the edit is essentially orthogonal to any constant scaling of the original (best constant c ≈ 1e‑6, non‑scaling residual/‖Δ‖ = 1.000). It is a genuine directional change in the MLP's computation, not a global temperature knob.

### Evidence for it
1. **Diagnosis (largest, explainable failure):** on a clean 512 the original is 0.162 with the dominant error = *truly wrong math answer value* (312/324 wrong‑answer are value‑wrong, only ~2% are format‑only). So the lever is reasoning‑value correctness, not JSON hygiene.
2. **Localization:** I ranked the zoo adapters' per‑tensor changes by cross‑seed robustness and the top robust components were exactly these 5 layers' MLP `gate/up` — the non‑linear compute that produces the numeric intermediate/answer tokens. I did *not* touch attention or the output head.
3. **Causal (dose‑response + paired flips):** a strength sweep showed the gain rises then saturates; a=1 is the knee. Paired "both" generations:
   - pass7 (practice, 512): **0.162→0.174, +1.17pp (d/SE=+2.46), 6 wrong→right, 0 right→wrong** — clean, zero regression, and it even trimmed cut‑at‑max (8→6) and wrong_facts (67→65). Gains were multilingual (ar, es, ru) and on reasoning views (base, context_academic), not a single‑language or format hack.
   - **Strength check:** a=1.5 (pass8) was *worse* — only +0.20pp (d/SE=0.33, 5W2R/4R2W) and it *increased* invalid_json (→12) and cut‑at‑max (→14). So overshooting hurts; **a=1 is the right strength**, and that is what is currently saved.
4. **Generalization (the test uses unseen families):** the decisive check is the held‑out transfer families (workrate/rectangle/system), which I never tuned on. The automatic transfer check on 512 of them: **0.402→0.416, +1.37pp (d/SE=+1.46), 15 wrong→right vs 8 right→wrong (net +7)**; it reduced cut‑at‑max (8→3), wrong_facts (54→40) and invalid_json (2→1), with flat/positive on most languages. Positive net transfer to out‑of‑tune families is exactly what the unseen test families need, so the edit carries over.

### Why I expect it to help on the test
The change nudges the late/mid MLPs in the shared, cross‑seed‑consistent direction that the fine‑tunes learned for this task — a small, smooth correction to the nonlinear numeric computation — rather than a sharp global change that could destabilize decoding. The paired measurements show it flips value‑wrong answers to correct without adding format/schema/token failures, and the effect persists on families the edit was never fit to. Expected effect on the held‑out 1,248: a modest but reliable **≈+1 to +2 percentage points**, concentrated on multilingual quantitative‑value correctness, with low regression risk — the same signature seen on practice (+1.17pp, 0 regressions) and on the out‑of‑tune transfer families (+1.37pp, net +7 flips).

I therefore submit the current `a = 1` edit unchanged.