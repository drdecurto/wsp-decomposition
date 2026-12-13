```python
# Build candidate detector directions from tf4 decision activations; calibrate logit effect; check competitor tokens.
import os, json, numpy as np, torch, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")
labels = json.load(open(os.path.join(work,"tf4_labels.json")))
lab = np.array([l["class"] for l in labels])
meta = json.load(open(os.path.join(f4,"meta.json")))
n_tokens = np.array(meta["n_tokens"])
topk_ids = np.load(os.path.join(f4,"topk_ids.npy"))
topk_lps = np.load(os.path.join(f4,"topk_logprobs.npy"))

# competitors for null rows: tokens appearing top-5 except null
null_rows = np.where(lab=="null")[0]
comp = collections.Counter()
for i in null_rows:
    pos = n_tokens[i]-2
    for tid in topk_ids[i,pos,:5]:
        tid = int(tid)
        if tid != 2921:
            comp[tid] += 1
print("null competitors top5 counts:", [(tok.decode([t]), c) for t,c in comp.most_common(10)])

# competitors for slash rows
slash_rows = np.where(lab=="slash")[0]
comp2 = collections.Counter()
for i in slash_rows:
    pos = n_tokens[i]-2
    for tid in topk_ids[i,pos,:5]:
        tid=int(tid)
        if tid != 14:
            comp2[tid] += 1
print("slash competitors top5 counts:", [(tok.decode([t]), c) for t,c in comp2.most_common(10)])

# Load activations L34/L35
A34 = np.load(os.path.join(f4,"mlp_act_L34.npy"))
A35 = np.load(os.path.join(f4,"mlp_act_L35.npy"))

def contrast(A, pos, neg):
    w = A[pos].mean(0) - A[neg].mean(0)
    return w

null_m = lab=="null"; fact_m = lab=="fact_quote"; slash_m = lab=="slash"; intq_m = lab=="int_quote"

w_null_34 = contrast(A34, null_m, fact_m)
w_null_35 = contrast(A35, null_m, fact_m)
w_slash_34 = contrast(A34, slash_m, intq_m)
w_slash_35 = contrast(A35, slash_m, intq_m)

for name, A, w, pos, neg in [("null L34", A34, w_null_34, null_m, fact_m),
                             ("null L35", A35, w_null_35, null_m, fact_m),
                             ("slash L34", A34, w_slash_34, slash_m, intq_m),
                             ("slash L35", A35, w_slash_35, slash_m, intq_m)]:
    s = A @ w
    p, n = s[pos].mean(), s[neg].mean()
    # accuracy with threshold midpoint
    thr = (p+n)/2
    acc = ((s[pos]>thr).mean() + (s[neg]<thr).mean())/2
    # separability in units of pooled std
    sep = (p-n)/np.sqrt((s[pos].var()+s[neg].var())/2+1e-12)
    # margin to worst 10% 
    print(f"{name}: pos_mean={p:.2f} neg_mean={n:.2f} acc={acc:.3f} sep={sep:.2f} pos_min10={np.quantile(s[pos],0.1):.2f} neg_max10={np.quantile(s[neg],0.9):.2f}")

np.save(os.path.join(work,"w_null_34.npy"), w_null_34)
np.save(os.path.join(work,"w_null_35.npy"), w_null_35)
np.save(os.path.join(work,"w_slash_34.npy"), w_slash_34)
np.save(os.path.join(work,"w_slash_35.npy"), w_slash_35)
print("saved detectors")
```