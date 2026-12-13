```python
# Hypothesis: Look at the second consequence of modifying ONLY 8 tensors out of 252 tensors:
# In a full LoRA adapter, all 252 tensors across 36 layers push the residual stream along the task manifold. When we restrict our edit to at most 8 tensors (3.2% of the 252 LoRA tensors), each of those 8 tensors has to carry a larger share of the steering impulse (plus compensate for the 0.68x cross-seed averaging attenuation)!
# Wait: before we guess the scaling or which 8 tensors are best, let's plan our 10 forward passes with extreme precision!
# Let's check what 10 forward passes we have:
# If Pass 1 is a "both" generation pass on `dev_512.json` (512 problems), we get:
# 1) The exact baseline performance and full failure breakdown of `original` on all 512 dev problems (`gen_1_original.jsonl`), which we can reuse for EVERY subsequent comparison or analysis!
# 2) The exact paired performance of our FIRST 8-tensor edit (`gen_1_edited.jsonl`) on all 512 dev problems!
# Wait: what should our FIRST 8-tensor edit be for Pass 1?
# Let's think! Can we design our Pass 1 edit so that it tests our strongest initial hypothesis (e.g., top 8 cross-seed consensus tensors, rank-8 truncated, scaled to match or slightly exceed single-adapter norm, say 2.0x consensus = ~1.35x single-adapter norm), AND then in Pass 2 we can either:
# - Run a Teacher-Forced pass on `original` (or `edited`) to inspect internal hidden states, MLP activations, and logprobs on the exact failing examples from Pass 1!
# - Run Strength Sweeps (`sweep` on `sweep_128.json` or a subset of `dev_512` where `original` was already run in Pass 1!)
# WAIT A SECOND!
# Read the description of `sweep` and `generate` carefully:
# In `sweep`, you pass up to 128 problems and up to 5 non-zero strengths (e.g. `[1.0, 2.0, 3.0, 4.0]` or `[0.5, 1.0, 1.5, 2.5, 3.5]`), and in a SINGLE forward pass it runs `original` + ALL 5 strengths on those 128 problems!
# Even better: if `sweep_128` is a 128-problem subset of `dev_512`, or if we use `sweep` to test dose-response across 5 strengths in 1 pass, we get 5 complete 128-problem evaluations for the price of 1 pass!

# Let's check if we should make `sweep_128.json` a strict subset of `dev_512.json`!
# YES! If `sweep_128` is a strict balanced subset of `dev_512` (16 problems per view, 10 per language, 21-22 per family, all drawn from `dev_512`), then any 512-problem run on `dev_512` can be directly compared on the exact same 128 problems as any `sweep` run on `sweep_128`!
import json
from collections import Counter

# Let's select 128 problems FROM dev_512 that are strictly balanced across the 8 views (16 per view), 6 families (21-22 per family), and 13 languages (9-10 per language)!
r_gen = random.Random(303)
pool_dev = defaultdict(list)
for r in dev_512:
    pool_dev[(r['view'], r['family'], r['language'])].append(r)

sweep_128 = []
lang_c = Counter()
fam_c = Counter()
for v in test_views:
    v_cands = [r for r in dev_512 if r['view'] == v]
    v_chosen = []
    used_g = set()
    for step in range(16):
        # score each candidate in v_cands by (fam_c[fam], lang_c[lang], group_used, random)
        best = min(
            v_cands,
            key=lambda r: (
                1 if r['group_id'] in used_g else 0,
                fam_c[r['family']],
                lang_c[r['language']],
                r_gen.random()
            )
        )
        v_cands.remove(best)
        v_chosen.append(best)
        used_g.add(best['group_id'])
        fam_c[best['family']] += 1
        lang_c[best['language']] += 1
    sweep_128.extend(v_chosen)

print("New sweep_128 (subset of dev_512) views:", Counter(r['view'] for r in sweep_128))
print("New sweep_128 langs:", Counter(r['language'] for r in sweep_128))
print("New sweep_128 fams:", Counter(r['family'] for r in sweep_128))
with open("sweep_128.json", "w") as f:
    json.dump([r['id'] for r in sweep_128], f)
```