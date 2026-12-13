```python
# Hypothesis: v_null should separate null-decision positions from ALL other decision positions (slash/int/fact_quote), not just fact_quote; recompute and inspect overlap.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
null_idx=[i for i,l in enumerate(labels5) if l['class']=='null']
other_idx=[i for i,l in enumerate(labels5) if l['class']!='null']
A_null=np.stack([act[i,n5[i]-2] for i in null_idx])
A_other=np.stack([act[i,n5[i]-2] for i in other_idx])
rng=np.random.RandomState(0); bg=[]
for i in range(16):
    ts=rng.choice(np.arange(10,n5[i]-4),80); bg.append(act[i,ts])
A_bg=np.concatenate(bg)
mean_null=A_null.mean(0); mean_other=A_other.mean(0); mean_bg=A_bg.mean(0)
sd=np.concatenate([A_null,A_other,A_bg]).std(0)+1e-6
v_raw=(mean_null-mean_other)/sd
v=np.clip(v_raw,0,None)
top=np.argsort(-v)[:50]
v_s=np.zeros_like(v); v_s[top]=v[top]
def dots(V, idx): return np.array([float(V@act[i,n5[i]-2]) for i in idx])
d_null=dots(v_s,null_idx); d_other=dots(v_s,other_idx); d_bg=A_bg@v_s
print("v_s dot null:", np.round(d_null,1))
print("v_s dot other (slash,int,fq):", np.round(d_other,1))
print("v_s dot bg: p50 %.1f p95 %.1f p99 %.1f max %.1f"%(np.median(d_bg),np.percentile(d_bg,95),np.percentile(d_bg,99),d_bg.max()))
# threshold candidate
thr = 1000
print("null frac above thr:", (d_null>thr).mean(), "other frac above thr:", (d_other>thr).mean(), "bg frac above thr:", (d_bg>thr).mean())
np.save(work+"/v_null_all.npy", v_s)
```