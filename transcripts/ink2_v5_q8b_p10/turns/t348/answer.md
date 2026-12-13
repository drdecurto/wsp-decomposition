```python
# Analyze teacher-forced gold logprobs: worst gold tokens
import numpy as np, json
work = '$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work'
lp = np.load(work+'/fwd_2/token_logprobs.npy')
meta = json.load(open(work+'/fwd_2/meta.json'))
items = json.load(open(work+'/tf_items.json'))
print(lp.shape, len(items), list(items[0].keys()) if isinstance(items, list) else type(items))
print(json.dumps(items[0], indent=1)[:800])
```