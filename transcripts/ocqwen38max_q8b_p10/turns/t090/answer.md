```python
# Hypothesis: inspect the 4 null items in tf5 to understand the low-response sample and find neurons robust across all null samples.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
items5 = json.load(open(work+"/tf5_items.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
null_idx=[i for i,l in enumerate(labels5) if l['class']=='null']
for i in null_idx:
    l=labels5[i]
    print("\nid",l['id'],"family",l['family'],"lang",l['language'],"view",l['view'],"n",n5[i])
    print("completion:", items5[i]['completion'][-120:])
    print("prefix_tail:", l['prefix_tail'][-120:])
# per-neuron across null at decision position
A_null=np.stack([act[i,n5[i]-2] for i in null_idx])
# find neurons with min across null > 5 and max across other decision < 1
other_idx=[i for i,l in enumerate(labels5) if l['class']!='null']
A_other=np.stack([act[i,n5[i]-2] for i in other_idx])
cand=[]
for j in range(act.shape[-1]):
    mn=A_null[:,j].min(); mx=A_null[:,j].max()
    omx=A_other[:,j].max()
    if mn>5 and omx<1:
        cand.append((mn,mx,omx,j))
cand.sort(reverse=True)
print("\nrobust null neurons (min_null>5, max_other<1):", len(cand))
for c in cand[:20]:
    print(c)
```