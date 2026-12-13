The first causal test did not support the late-MLP edit: on 256 paired prompts it changed accuracy from 16.41% to 16.02% (0 wins, 1 regression). I’ll reject that edit and test a more consistent late-layer direction from the v4c seeds, using a dose-response sweep on a fresh sample. The seed-to-seed agreement is modest, so this remains a hypothesis rather than an established mechanism.```python
# Hypothesis: v4c's more consistent late MLP gate updates are a better targeted candidate than the noisy mined-adapter average.
import torch, json, random, os
for n in list(chosen): drop_edit(n)
v4=["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]
chosen2=[f"model.layers.{l}.mlp.gate_proj.weight" for l in [27,29,30,34,35]]
for n in chosen2:
    delta=torch.stack([adapter_delta(a,n).float() for a in v4]).mean(0)
    save_edit(n,load_original(n)+delta)
    print(n,"rel",round((delta.norm()/load_original(n).norm()).item(),6))
# entirely new instances/groups from practice where available
used={r["group_id"] for r in sample[:256]}
cand=[r for r in rows if r["group_id"] not in used]
by={}
for r in cand: by.setdefault(r["group_id"],[]).append(r)
random.seed(345); gs=list(by); random.shuffle(gs)
hold=[random.choice(by[g]) for g in gs[:128]]
with open("trial2_ids.json","w") as f: json.dump([r["id"] for r in hold],f)
print("prompts",len(hold),"groups",len(set(r["group_id"] for r in hold)))
```
