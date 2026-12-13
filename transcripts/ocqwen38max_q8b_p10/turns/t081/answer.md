```python
# Hypothesis: build and test a missing-fact 'null' edit direction: find L35 activation direction separating null-decision vs fact_quote-decision, and a residual direction boosting null vs quoted-? tokens.
import json, numpy as np, torch
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")
null_idx = [i for i,l in enumerate(labels5) if l["class"]=="null"]
fq_idx   = [i for i,l in enumerate(labels5) if l["class"]=="fact_quote"]
A_null = np.stack([act[i, n5[i]-2] for i in null_idx])
A_fq   = np.stack([act[i, n5[i]-2] for i in fq_idx])
# background
rng=np.random.RandomState(0)
bg=[]
for i in range(16):
    ts=rng.choice(np.arange(10,n5[i]-4), 80)
    bg.append(act[i,ts])
A_bg=np.concatenate(bg)
m_null=A_null.mean(0); m_fq=A_fq.mean(0); m_bg=A_bg.mean(0)
sd=np.concatenate([A_null,A_fq,A_bg]).std(0)+1e-6
v_raw=(m_null-m_fq)/sd
top=np.argsort(-v_raw)
print("v top neurons", top[:20], np.round(v_raw[top[:20]],2))
for j in top[:12]:
    print(j, "null", np.round(A_null[:,j],1), "fq", np.round(A_fq[:,j],1), "bg_mean %.2f"%m_bg[j])
# token ids
for s in [' "?"', ' "?', '"', 'null', ' null']:
    ids=tok.encode(s, add_special_tokens=False).ids
    print(repr(s), ids, [tok.decode([x]) for x in ids])
```