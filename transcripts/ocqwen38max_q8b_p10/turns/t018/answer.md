```python
# Hypothesis: at the token immediately after the answer key opening quote, the model's top tokens will reveal whether it tends to start a decimal or an exact rational; inspect topk.
import numpy as np, json, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
fwd = os.path.join(work, "fwd_2")
meta = json.load(open(os.path.join(fwd, "meta.json")))
tl = np.load(os.path.join(fwd, "token_logprobs.npy"))
topk_ids = np.load(os.path.join(fwd, "topk_ids.npy"))
topk_lp = np.load(os.path.join(fwd, "topk_logprobs.npy"))
labels = json.load(open(os.path.join(work, "tf_labels.json")))
print("meta:", {k:v for k,v in meta.items() if k!='return'} if isinstance(meta,dict) else meta)
print("tl shape:", tl.shape, "topk ids shape:", topk_ids.shape)
# find last non-NaN position for first few rows
for i in range(3):
    vals = tl[i]
    nonnan = np.where(~np.isnan(vals))[0]
    print(i, labels[i], "last nonnan pos:", nonnan[-1] if len(nonnan) else None, "len:", len(vals), "last logprob:", vals[nonnan[-1]] if len(nonnan) else None)
```