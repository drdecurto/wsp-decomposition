

This is the key diagnostic: **the model's confidence collapse is in the ANSWER segment** (mean gold‑token logprob −3.79, 20% of items < −5), while **status (−0.00) and facts (−0.39) are essentially already certain** when the gold prefix is given. So the fixable weakness is *computing the numeric answer value* — concentrated in the arithmetic families (workrate −5.18, mean −4.86, energy −4.61, variance −4.31) and the boundary view (−5.70). JSON/format and status are not the bottleneck.

The top‑8‑by‑magnitude mined edit was accuracy‑neutral, so I'll use the **dense teacher‑forced answer‑segment likelihood as a causal score**: run the same 1024 gold completions through the *edited* model and see whether my current edit makes the gold answer more or less likely. First confirm the edit is still saved.

```python
# H: confirm current saved edit before teacher-forced 'edited' pass (dense answer-segment causal probe)
import os, torch
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
print('edited() =', edited())
print('tf_items2 present:', os.path.exists(WORK+'/tf_items2.json'))
print('orig fwd_3 present:', os.path.exists(WORK+'/fwd_3/token_logprobs.npy'))
# report magnitude of current edit vs original for each tensor (should be ~1.0 gate, ~0.9 up)
for t in edited():
    d=(load(t)-load_original(t))
    print('  ',t,'Δnorm=%.3f'%float(d.norm()), 'orig=%.1f'%float(load_original(t).norm()))
```