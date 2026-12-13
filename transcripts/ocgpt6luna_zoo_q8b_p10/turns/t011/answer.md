The dominant failure is incorrect numeric answers; JSON/schema failures and truncation are much less common. Examples include decimal approximations where exact rational strings are required, suggesting that reasoning/output behavior—not merely formatting—is a major issue. Across three independently seeded mined adapters, the largest recurring changes are in late MLP gate projections, especially layers 29–30 and 34–35. I’ll test a compact late-MLP adapter edit against the original on a paired sample before deciding whether to keep it.```python
# Hypothesis: shared late-MLP mined-adapter updates improve computation while avoiding broad, untested changes elsewhere.
import torch, numpy as np, json, random, os
ad=["v2_mined","v2_mined_s1","v2_mined_s2"]
chosen=[]
for layer in [29,30,34,35]:
    for proj in ["gate_proj","up_proj"]:
        chosen.append(f"model.layers.{layer}.mlp.{proj}.weight")
for n in chosen:
    ds=[adapter_delta(a,n).float() for a in ad]
    delta=torch.stack(ds).mean(0)
    rel=(delta.norm()/load_original(n).norm()).item()
    print(n,"rank<=48","rel",round(rel,6),"cos",round(float(torch.nn.functional.cosine_similarity(ds[0].flatten(),ds[1].flatten(),dim=0)),3))
    save_edit(n,load_original(n)+delta)
# select 256 diagnostic ids for paired candidate test
ids=[r["id"] for r in sample]
random.seed(441)
random.shuffle(ids)
with open("trial_ids.json","w") as f: json.dump(ids[:256],f)
print("saved",len(chosen),"edit tensors")
```
