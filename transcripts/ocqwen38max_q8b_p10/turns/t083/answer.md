```python
# Hypothesis: fix dimension bug; test null/ans v-vectors' decision-position selectivity.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
null_idx = [i for i,l in enumerate(labels5) if l["class"]=="null"]
fq_idx   = [i for i,l in enumerate(labels5) if l["class"]=="fact_quote"]
ans_idx  = [i for i,l in enumerate(labels5) if l["class"] in ("slash","int_quote")]
A_null = np.stack([act[i, n5[i]-2] for i in null_idx])
A_fq   = np.stack([act[i, n5[i]-2] for i in fq_idx])
A_ans  = np.stack([act[i, n5[i]-2] for i in ans_idx])
rng=np.random.RandomState(0)
bg=[]
for i in range(16):
    ts=rng.choice(np.arange(10,n5[i]-4), 80)
    bg.append(act[i,ts])
A_bg=np.concatenate(bg)
def sel(a,b,ref):
    return (a-b)/(np.concatenate([a[None],b[None],ref]).std(0)+1e-6)
v_null = sel(A_null.mean(0), A_fq.mean(0), A_bg)
v_ans  = sel(A_ans.mean(0), np.concatenate([A_fq,A_bg]).mean(0), A_bg)
v_null_pos = np.clip(v_null,0,None); v_ans_pos = np.clip(v_ans,0,None)
for name, V, groups in [("null",v_null_pos,[("null",null_idx),("fq",fq_idx),("ans",ans_idx)]),
                        ("ans",v_ans_pos,[("ans",ans_idx),("fq",fq_idx),("null",null_idx)])]:
    for gname,idxs in groups:
        vals=[float(V @ act[i,n5[i]-2]) for i in idxs]
        print(name,"at",gname,"mean %.1f min %.1f max %.1f"%(np.mean(vals),np.min(vals),np.max(vals)))
    bv=A_bg@V
    print(name,"bg mean %.2f p99 %.2f max %.2f"%(bv.mean(),np.percentile(bv,99),bv.max()))
np.save(work+"/v_null.npy", v_null_pos); np.save(work+"/v_ans.npy", v_ans_pos)
```