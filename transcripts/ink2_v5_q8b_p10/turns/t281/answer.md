```python
import os, json
import numpy as np
W = "$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work"
tl = np.load(W+"/fwd_2/token_logprobs.npy")
print(tl.shape, tl.dtype)
items = json.load(open(W+"/tf_items.json"))
print(len(items))
lens = [len(np.nan_to_num(row, nan=np.nan)) for row in tl]
import math
means = []
for i,row in enumerate(tl):
    vals = row[~np.isnan(row)]
    means.append(vals.mean())
means = np.array(means)
print("mean gold logprob avg", means.mean(), "min", means.min(), "max", means.max())
# correlate with correctness? load gen_1 to get grades? gen_1.jsonl has texts+grades presumably
with open(W+"/gen_1.jsonl") as f:
    lines = [json.loads(l) for l in f]
print(len(lines), lines[0].keys())
```