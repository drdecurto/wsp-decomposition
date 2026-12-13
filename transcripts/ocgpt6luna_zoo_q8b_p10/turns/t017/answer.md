```python
# Hypothesis: the tested MLP-gate edits were ineffective; identify more seed-stable attention/MLP update directions before spending another generation pass.
import torch, numpy as np
for n in chosen2: drop_edit(n)
grps=[["v2_random","v2_random_s1","v2_random_s2"],
      ["v2_mined","v2_mined_s1","v2_mined_s2"],
      ["v4c_8b_s1","v4c_8b_s2","v4c_8b_s3"]]
names=list(adapter_tensors("v2_random"))
summ=[]
for n in names:
    # average pairwise cosine across three seeds for each training recipe
    cs=[]; nr=[]
    for grp in grps:
        ds=[adapter_delta(a,n).float().flatten() for a in grp]
        cs += [torch.nn.functional.cosine_similarity(ds[i],ds[j],dim=0).item()
               for i in range(3) for j in range(i)]
        nr.append(float(torch.stack(ds).norm(dim=1).mean()/load_original(n).norm()))
    summ.append((float(np.mean(cs)),float(np.mean(nr)),n))
print("most consistent",sorted(summ,reverse=True)[:20])
print("by component mean cosine",{
 c:round(float(np.mean([x[0] for x in summ if f".{c}." in x[2]])),3)
 for c in ["self_attn.q_proj","self_attn.k_proj","self_attn.v_proj","self_attn.o_proj",
           "mlp.gate_proj","mlp.up_proj","mlp.down_proj"]})
```