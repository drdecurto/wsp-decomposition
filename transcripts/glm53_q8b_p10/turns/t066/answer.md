```
# Explore current state: work folder contents and key files
import os
work = "$WSP_ROOT/wsp/runs/glm53_q8b_p10/work"
for f in sorted(os.listdir(work)):
    p = os.path.join(work, f)
    if os.path.isfile(p)
        print(f"{f:50s} {os.path.getsize(p):>12,} bytes")
    else:
        print(f"{f:50s} DIR")
```**What the measurements mean**

You've already used 1 of your 10 forward passes. The remaining tool budget breaks down like this:

- **9 `forward` passes remain.** Each one is either a `GENERATION` (up to 512 problems, original vs. edited, with accuracy diff + failure counts) or a `TEACHER-FORCED` pass (log-probs, hidden states, MLP activations on up to 1,024 texts / 524,288 tokens).
- **~259 Python runs remain** (300 total budget). These are for diagnosis, localization, computing edits, and writing state to `/work`.

**The real constraint is the forward-pass budget, not compute time.** A `TEACHER-FORCED` pass is your *dense measurement* tool: it can give you, for a batch of texts, the log-probability of a gold (or any) completion, token log-probabilities, per-layer hidden states, and MLP activations. These are the cheapest way to test a hypothesis about *where* the network is failing (e.g., a specific layer/head/neuron that fires on a failure mode).

A `GENERATION` pass is the only way to measure end-to-end accuracy (`wrong_status`, `wrong_facts`, `wrong_answer`, `cut_at_max_tokens`, etc.) and to A/B test an edit vs. the original. You have 9 of these left.

**Recommended strategy for the remaining budget:**

1. **1–2 `forward` passes for dense failure diagnosis.** Use `TEACHER-FORCED` with `"items": [{"id": ..., "completion": "gold"}]` on a mix of problem views/languages where the model typically fails (boundary → `needs_clarification`, expansion/paraphrase robustness, distractor filtering, counterfactual number changes). Collect `hidden_states` and `mlp_act` around the layers where reasoning-relevant computation is known to happen in models this size (roughly layers 15–30 in Qwen3-8B), plus `token_logprobs` to see where the gold completion's probability drops. This is where you identify *specific* components (heads, MLP neurons, directions) whose activation differs between solved and failed problems.

2. **1–2 `forward` passes for dose–response confirmation.** Once you've localized a candidate component and computed an edit (e.g., a targeted change to specific rows/columns of an attention `q/k/v/o_proj` weight, or a subset of MLP `gate/up/down_proj` neurons), run `TEACHER-FORCED` with `"model": "edited"` to confirm the intervention actually *changes* the relevant activations / gold-completion log-prob in the predicted direction, across several strengths of the same edit. This is exactly the "show that changing it changes the behaviour you predicted" requirement from the task.

3. **4–5 `GENERATION` passes to select and validate the final edit.** Reserve at least one pass for a held-out set of `group_id`s (as the task advises) to confirm the gain isn't overfit to the practice problems. This pass gives you `accuracy difference edited - original with its standard error`, plus `wrong->right` and `right->wrong` counts, which is the cleanest signal for accepting/rejecting a candidate edit.

**Practical tip:** keep a running `notes.md` in `/work` with every measurement, the failure taxonomy, and the exact tensors you changed. If a kernel restart wipes your in-memory variables, that file is your only record of what you've already tried and why. (The task text explicitly says it's shown to you again if the conversation is restarted — so keep it current.)