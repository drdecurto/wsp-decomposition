```python
# Hypothesis: tune v_null with top-100 neurons for better separation; compute u_null from lm_head/final-norm and required delta for a desired logit margin.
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
sd=np.concatenate([A_null,A_other,A_bg]).std(0)+1e-6
v_raw=(A_null.mean(0)-A_other.mean(0))/sd
for K in [50,100,200]:
    top=np.argsort(-v_raw)[:K]
    v_s=np.zeros_like(v_raw); v_s[top]=np.clip(v_raw[top],0,None)
    d_null=np.array([float(v_s@act[i,n5[i]-2]) for i in null_idx])
    d_other=np.array([float(v_s@act[i,n5[i]-2]) for i in other_idx])
    d_bg=A_bg@v_s
    print("K",K,"null",np.round(d_null,0),"other max",d_other.max(),"bg p99 %.0f"%np.percentile(d_bg,99))
# choose K=100
K=100; top=np.argsort(-v_raw)[:K]
v_s=np.zeros_like(v_raw); v_s[top]=np.clip(v_raw[top],0,None)
np.save(work+"/v_null_k100.npy", v_s)
# u_null: null token 2921 vs ' "?"' 82729 and '"' 1
W = load("lm_head.weight").numpy()
nw = load("model.norm.weight").numpy()
wd = W[2921] - 0.5*W[82729] - 0.5*W[1]
u = nw * wd
print("||u||", np.linalg.norm(u), "||wd||", np.linalg.norm(wd))
# S = sum wd*nw*u = ||nw*wd||^2
S = float((wd*nw) @ u)
print("S", S)
def rms(x): return np.sqrt(np.mean(x*x)+1e-6)
for i in null_idx+other_idx:
    va = float(v_s @ act[i,n5[i]-2])
    r = rms(h36[i,n5[i]-2])
    print(labels5[i]['class'][:6], "v@a %.0f rms %.2f margin_per_delta %.4f" % (va, r, S*va/r))
```