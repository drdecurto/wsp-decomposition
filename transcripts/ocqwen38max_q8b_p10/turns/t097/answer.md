```python
# Inspect fwd_4 arrays and derive class-selective activation directions robustly.
import os, json, numpy as np, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4=os.path.join(work,"fwd_4")
labels=json.load(open(os.path.join(work,"tf4_labels.json")))
lab=np.array([l["class"] for l in labels])
# print shapes of first few arrays
for fn in ["hidden_L35.npy","hidden_L36.npy","mlp_act_L30.npy","mlp_act_L34.npy","mlp_act_L35.npy","topk_ids.npy","topk_logprobs.npy","token_logprobs.npy"]:
    p=os.path.join(f4,fn)
    if os.path.exists(p):
        a=np.load(p)
        print(fn, a.shape, a.dtype)
```