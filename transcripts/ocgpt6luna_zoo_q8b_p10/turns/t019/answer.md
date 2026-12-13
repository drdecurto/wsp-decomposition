```python
# Hypothesis: the comparatively seed-stable MLP down-projection changes may be more useful than the previously tested gate edits.
import torch, json, random
ad=["v2_random","v2_random_s1","v2_random_s2",
    "v2_mined","v2_mined_s1","v2_mined_s2",
    "v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]
chosen3=[f"model.layers.{l}.mlp.down_proj.weight" for l in [31,35]]
for n in chosen3:
    # Average independent adapters to suppress seed-specific components.
    delta=torch.stack([adapter_delta(a,n).float() for a in ad]).mean(0)
    save_edit(n,load_original(n)+delta)
    print(n,"rank<=144","relative_norm",round((delta.norm()/load_original(n).norm()).item(),6))
# Paired diagnostic set, with broad language/view coverage from baseline sample.
random.seed(731)
ids=[r["id"] for r in sample]
random.shuffle(ids)
with open("trial3_ids.json","w") as f: json.dump(ids[:384],f)
print("n",384)
```