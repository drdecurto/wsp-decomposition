

```python
# Analyze fwd_3/fwd_4 token_logprobs (teacher-forced gold) to understand edit effect; align tf_items
import json, os, numpy as np
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"

for f in ["tf_items.json","tf_items2.json"]:
    d=json.load(open(os.path.join(WORK,f)))
    print(f, "n=",len(d), "item0=", str(d[0])[:300])

lp3=np.load(os.path.join(WORK,"fwd_3","token_logprobs.npy"))
lp4=np.load(os.path.join(WORK,"fwd_4","token_logprobs.npy"))
print("\nlp3 shape", lp3.shape, "lp4 shape", lp4.shape)
# How much do they differ (where defined)
d=np.abs(lp3-lp4)
mask=~np.isnan(d)
print("defined cells:", mask.sum())
print("mean|dlp| where defined:", d[mask].mean() if mask.sum() else None)
# Per-row (text) mean delta
rowd = np.nanmean(lp3-lp4, axis=1)
print("row mean(dlp3-dlp4): overall", rowd.mean(), "pos frac", (rowd>0).mean())
print("rowd percentiles 10/50/90:", np.nanpercentile(rowd,[10,50,90]))
```