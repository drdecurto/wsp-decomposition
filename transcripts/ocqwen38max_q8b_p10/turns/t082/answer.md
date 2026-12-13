```python
# Hypothesis: verify candidate v-vectors' per-token specificity on tf5 traces before editing down_proj L35; check where null-selective and slash-selective neurons fire.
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
    return (a-b)/(np.concatenate([a,b,ref]).std(0)+1e-6)
v_null = sel(A_null.mean(0), A_fq.mean(0), A_bg)
v_ans  = sel(A_ans.mean(0), np.concatenate([A_fq,A_bg]).mean(0), A_bg)
# zero negative weights to keep excitatory/selective
v_null_pos = np.clip(v_null,0,None); v_ans_pos = np.clip(v_ans,0,None)
# dot with decision activations
for name, V, Is in [("null",v_null_pos,[null_idx,fq_idx,ans_idx]), ("ans",v_ans_pos,[ans_idx,fq_idx,null_idx])]:
    labs=["own","other1","other2"]
    for k,idxs in enumerate(Is):
        vals=[float(V @ act[i,n5[i]-2]) for i in idxs]
        print(name, labs[k], "mean %.1f min %.1f max %.1f" % (np.mean(vals), np.min(vals), np.max(vals)))
    # background dots
    bv=A_bg @ V
    print(name, "bg mean %.2f p99 %.2f max %.2f" % (bv.mean(), np.percentile(bv,99), bv.max()))
```