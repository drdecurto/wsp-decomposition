```python
# Hypothesis: find neurons selective for answer-value decision positions (slash/int_quote), excluding facts/null decision positions, using tf5 per-token acts.
import json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
ans_idx = [i for i,l in enumerate(labels5) if l["class"] in ("slash","int_quote")]
fac_idx = [i for i,l in enumerate(labels5) if l["class"] in ("null","fact_quote")]
A_ans = np.stack([act[i, n5[i]-2] for i in ans_idx])
A_fac = np.stack([act[i, n5[i]-2] for i in fac_idx])
# background from random middle tokens of all 16
rng=np.random.RandomState(0)
bg=[]
for i in range(16):
    ts=rng.choice(np.arange(10,n5[i]-4), 60)
    bg.append(act[i,ts])
A_bg=np.concatenate(bg)
mean_ans=A_ans.mean(0); mean_fac=A_fac.mean(0); mean_bg=A_bg.mean(0)
std_all=np.concatenate([A_ans,A_fac,A_bg]).std(0)+1e-6
sel_ans=(mean_ans-mean_bg)/std_all
sel_vs_fac=(mean_ans-mean_fac)/std_all
print("ans decision mean top:", np.argsort(-mean_ans)[:20], np.round(np.sort(mean_ans)[-20:],1))
top=np.argsort(-sel_ans)
print("sel_ans top", top[:20], np.round(sel_ans[top[:20]],2))
print("ans means", np.round(mean_ans[top[:20]],1))
print("fac means", np.round(mean_fac[top[:20]],1))
print("bg means", np.round(mean_bg[top[:20]],1))
top2=np.argsort(-sel_vs_fac)
print("sel_vs_fac top", top2[:20], np.round(sel_vs_fac[top2[:20]],2))
```