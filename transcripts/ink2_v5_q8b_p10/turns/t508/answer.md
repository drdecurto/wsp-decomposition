```python
# Estimate forward-pass memory feasibility is fine (540GB RAM, 16GB weights).
# Now: think about what targeted weight edit could fix the DOMINANT failure mode.
# Failure decomposition (216 wrong_answer of 303 fails):
#   175 wrong value (genuinely incorrect arithmetic/reasoning)
#   36 decimal approximation of exact rational (format contract violation)
#   2 unparseable
# If the contract demands exact rational strings, teaching the model to emit fractions would fix ~36-40 cases (~11% of failures)
# without fixing reasoning. That's a real, measurable gain.
# Look at WHY it outputs decimals: does the system prompt strongly demand rational strings? Yes: "Use exact rational strings for numbers."
# Check teacher-forced: how does gold's probability compare to the model's chosen token at answer positions?
import numpy as np, json, os
os.chdir('$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work')
items = json.load(open('tf_items.json'))
lp = np.load('fwd_2/token_logprobs.npy')
tk = np.load('fwd_2/topk_ids.npy')
tkp = np.load('fwd_2/topk_logprobs.npy')
# overall: fraction of gold-token positions where gold token is NOT top-1
import math
n=0; nottop1=0; top1_lp=[]
for i in range(lp.shape[0]):
    T = ~np.isnan(lp[i])
    for t in range(lp.shape[1]):
        if not T[t]: continue
        n+=1
        top1_lp.append(tkp[i,t,0])
        # gold token is lp[i,t]; check if it's top-1
print('positions', n, 'mean top1 logprob', np.mean(top1_lp))
```