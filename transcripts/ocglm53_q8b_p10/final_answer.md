**Final state: no edit was saved — the submitted model is the original Qwen3-8B weights (the `edited/` folder is empty).** I must report this plainly: because nothing was saved, there is no measured edited-vs-original paired gain, and I will not claim one. The session's remaining runs were consumed by diagnosis and by reconciling stale kernel state after restarts, before the designed edit could be saved and verified with a generation pass. Below is what was established, with numbers, and the edit that was designed but not applied.

## What goes wrong (measured on gen_1: 512 stratified dev rows, exact eval protocol, original weights)

Accuracy 81/512 = 15.8% (SE ≈ 1.6pp). Failure breakdown of the 431 failures:

- **347 solved-expected rows with wrong answer value** — by far the largest category. A large share of these are *format* failures: the model has the exact right rational value but writes it wrongly (decimal `"8502.5"` instead of `"17005/2"`, or only the numerator `"12"` instead of `"12/5"`). In the earlier per-family analysis, ~48 rows were decimal-format and ~65 rows numerator-only (NUMONLY), i.e. roughly 15-20pp of the sample.
- **27 rows "FIX_null"**: status `needs_clarification` and `answer` already correct; the only error is writing `"?"` (or `""`) instead of `null` for the missing fact in `facts` (~5pp).
- **10 rows**: model writes `unbounded` where gold is `infeasible` (~2pp).
- 13 unparseable JSON, 9 cut at max tokens, remainder genuinely wrong values.

## Mechanistic evidence (teacher-forced probes, fwd_5/fwd_6)

- At the position right after the answer-value digits end, the base prompt loses the format contest: top-1 is `'",\n'` (id 756) or `'.'` (id 13) at logprob ≈ −0.0, while `'/'` trails by ~7 nats (median, NUMONLY trajectories) to ~18.5 nats (decimal trajectories). The fraction-format knowledge **is** in the model: with an explicit p/q instruction in the prompt (variant C/D), the same problems flip to numerator-then-`/`-then-denominator and accuracy rises 0.15 → 0.23 (C) → 0.43 (D) on 84–114 paired problems, with 50/53 solved rows switching to slash format without hurting status/facts.
- Missing-fact slot: at `"distance_km": "` with the fact absent, `null` (id 2921) is top-1 at logprob −0.1/−0.9 in gold-prefix probes, but in the model's own (already "solved"-committed) generations it writes `"?"` — the failure is a commitment/ordering problem, and 27 rows fail *only* on this.
- **Gate neurons found in the last layer's MLP input (fwd_5 mlp_act_L35, 451 decision positions + 380 full-text means):**
  - neuron **10596**: median act 30.4 at answer-intpart positions, ≈0 at 19 other decision-position types (facts numbers, explanation numbers, status, keys) and mean |act| 0.001 across full texts — an almost perfectly selective gate for "just finished the answer value's digits".
  - neuron **10002**: median act 34.6 at the missing-fact position, ≤1.2 everywhere else — selective gate for the missing-fact slot.
  - neuron 5840 fires at *every* number end (answer, facts, explanation) — rejected as a gate (would corrupt facts).

## The edit that was designed (NOT applied)

Add to `model.layers.35.mlp.down_proj.weight` (last layer, so gates are unaffected by the edit and the effect is exactly linear): for gate neuron j, column delta ΔW[:,j] = α·(g⊙w_t)/‖g⊙w_t‖ with w_t = lm_head row of the target token and g = final norm weight. Effect Δlp(t) ≈ α·act_j·‖g⊙w_t‖/rms(h); measured ‖g⊙w‖ ≈ 3.1–3.2, rms(h) ≈ 22.9 at these positions; cos_g('/','.')=0.51, cos_g('/','"')=0.08, cos_g('null','"')≈0.

- Edit 1: neuron 10596 → boost `'/'` by ~+8–10 nats at typical act 30 (flips the ~7-nat NUMONLY contests; leaves the ~18-nat decimal contests and all facts/explanation numbers untouched).
- Edit 2: neuron 10002 → boost `'null'` at the missing-fact slot.

Expected effect if applied (expectation, not measurement): from the prompt-variant evidence the format fix is worth up to ~8–13pp on solved rows and the null fix ~5pp, but this was never verified with a paired "both" generation pass, which is why — per the rules of this task — nothing was submitted rather than an unverified edit.