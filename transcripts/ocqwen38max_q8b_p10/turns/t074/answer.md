```python
# Hypothesis: a direction u = (W['/']-W['.']) scaled by final RMSNorm weight in layer-35 output space should correlate with observed '/'-vs-'.' margins; verify analytically using fwd_4 hidden_L36.
import json, numpy as np, torch, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
meta = json.load(open(work+"/fwd_4/meta.json"))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(work+"/fwd_4/topk_ids.npy")
topk_lp  = np.load(work+"/fwd_4/topk_logprobs.npy")
h36 = np.load(work+"/fwd_4/hidden_L36.npy")
W_head = load("lm_head.weight")  # (vocab, 4096)
norm_w = load("model.norm.weight")
print("W_head", W_head.shape, "norm_w", norm_w.shape)
d = (W_head[14] - W_head[13]).numpy()   # slash - dot
u = d * norm_w.numpy()
def rms(x): return np.sqrt(np.mean(x*x) + 1e-6)
idx_s = [i for i,l in enumerate(labels) if l['class']=='slash']
pred=[]; act=[]
for i in idx_s:
    h = h36[i]
    z = norm_w.numpy() * h / rms(h)
    pred.append(float((W_head[14]-W_head[13]).numpy() @ z))
    t=n_tokens[i]-2
    ids=topk_ids[i,t]; lps=topk_lp[i,t]
    r=int(np.where(ids==14)[0][0]); cr=int(np.where(ids==13)[0][0])
    act.append(lps[r]-lps[cr])
pred=np.array(pred); act=np.array(act)
print("n slash", len(idx_s))
print("corr pred vs actual margin:", np.corrcoef(pred, act)[0,1])
print("pred margin sign acc:", np.mean((pred>0)==(act>0)))
# what magnitude of residual addition gives ~ +1 logit? scale = d·(norm_w*h/rms) per unit u? actually adding delta*u to h: dz ≈ norm_w*delta*u/rms, dlogit ≈ delta * sum(d*norm_w*u)/rms = delta * ||d*norm_w||^2 / rms
scale = np.sum(d*norm_w.numpy()*u) / rms(h36[idx_s[0]])
print("approx logits per unit delta:", scale)
```