```python
# Hypothesis: build the slash-vs-dot edit analytically. Compute per-sample (v@a) at tf5 decision positions and the exact delta-margin a rank-1 down_proj L35 edit would produce, for dose-response selection.
import json, numpy as np, torch
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels5 = json.load(open(work+"/tf5_labels.json"))
meta5 = json.load(open(work+"/fwd_5/meta.json"))
n5 = np.array(meta5["n_tokens"])
act = np.load(work+"/fwd_5/mlp_act_L35.npy")      # (16,317,12288)
h36 = np.load(work+"/fwd_5/hidden_L36.npy")       # (16,317,4096)
topk_ids = np.load(work+"/fwd_5/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_5/topk_logprobs.npy")

slash_idx=[i for i,l in enumerate(labels5) if l['class']=='slash']
other_idx=[i for i,l in enumerate(labels5) if l['class']!='slash']
print("slash idx", slash_idx, "other", other_idx)

# decision activations
A_s = np.stack([act[i, n5[i]-2] for i in slash_idx])
A_o = np.stack([act[i, n5[i]-2] for i in other_idx])
# background positions (middle)
rng=np.random.RandomState(0)
bg=[]
for i in range(16):
    ts=rng.choice(np.arange(10,n5[i]-4),60)
    bg.append(act[i,ts])
A_bg=np.concatenate(bg)
def selvec(a,b,ref):
    return (a-b)/(np.concatenate([a[None],b[None],ref]).std(0)+1e-6)
v_raw = selvec(A_s.mean(0), np.concatenate([A_o,A_bg]).mean(0), A_bg)
# keep top excitatory neurons only for sparsity/selectivity
v = np.clip(v_raw,0,None)
top = np.argsort(-v)[:40]
print("v top neurons:", top.tolist())
print("v sel scores:", np.round(v_raw[top],2).tolist())
# dot products
def dots(V, idxs): return np.array([float(V@act[i,n5[i]-2]) for i in idxs])
print("v@a slash:", np.round(dots(v,slash_idx),1))
print("v@a other:", np.round(dots(v,other_idx),1))
bvd=A_bg@v; print("v@a bg p50/p99/max: %.1f %.1f %.1f"%(np.median(bvd),np.percentile(bvd,99),bvd.max()))
```