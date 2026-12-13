```python
# Hypothesis: construct candidate rank-1 directions from tf5: v_null from null vs other decision activations; compute u_null in residual space from lm_head + final norm; estimate dose using tf5 decision data.
import json, numpy as np, torch
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
h36 = np.load(work+"/fwd_5/hidden_L36.npy")
null_idx=[i for i,l in enumerate(labels5) if l['class']=='null']
other_idx=[i for i,l in enumerate(labels5) if l['class']!='null']
A_null=np.stack([act[i,n5[i]-2] for i in null_idx])
A_other=np.stack([act[i,n5[i]-2] for i in other_idx])
rng=np.random.RandomState(0); bg=[]
for i in range(16):
    ts=rng.choice(np.arange(10,n5[i]-4),80); bg.append(act[i,ts])
A_bg=np.concatenate(bg)
mean_null=A_null.mean(0); mean_rest=np.concatenate([A_other,A_bg]).mean(0)
sd=np.concatenate([A_null,A_other,A_bg]).std(0)+1e-6
v_raw=(mean_null-mean_rest)/sd
v=np.clip(v_raw,0,None)
# make sparse: keep top 50 neurons
top=np.argsort(-v)[:50]
print("top v neurons:", top.tolist())
v_s=np.zeros_like(v); v_s[top]=v[top]
def dots(V, idx): return np.array([float(V@act[i,n5[i]-2]) for i in idx])
d_null=dots(v_s,null_idx); d_other=dots(v_s,other_idx); d_bg=A_bg@v_s
print("v_s dot null:", np.round(d_null,1))
print("v_s dot other:", np.round(d_other,1))
print("v_s dot bg: p50 %.1f p99 %.1f max %.1f"%(np.median(d_bg),np.percentile(d_bg,99),d_bg.max()))
np.save(work+"/v_null_s.npy", v_s)
```