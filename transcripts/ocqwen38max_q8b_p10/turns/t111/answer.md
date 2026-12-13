```python
# Calibrate null edit: normalize detector, measure score distributions on decision/background rows, compute logit deltas per token.
import os, json, numpy as np, torch
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")
labels = json.load(open(os.path.join(work,"tf4_labels.json")))
lab = np.array([l["class"] for l in labels])
A35 = np.load(os.path.join(f4,"mlp_act_L35.npy"))
A_bg = np.load(os.path.join(work,"A_bg.npy"))
w = np.load(os.path.join(work,"w_null_35.npy")).astype(np.float64)

v = w / (np.linalg.norm(w)+1e-12)
s_null = A35[lab=="null"] @ v
s_fact = A35[lab=="fact_quote"] @ v
s_slash = A35[lab=="slash"] @ v
s_intq = A35[lab=="int_quote"] @ v
s_bg = A_bg @ v
print("detector score (unit direction) means/stds:")
for nm, s in [("null",s_null),("fact",s_fact),("slash",s_slash),("intq",s_intq),("bg",s_bg)]:
    print(f"  {nm}: mean={s.mean():.4f} std={s.std():.4f} min={s.min():.4f} max={s.max():.4f} p99={np.quantile(s,0.99):.4f}")

# logit direction: null vs question-mark family
lm_head = load("lm_head.weight")
ids = {"null":2921, "?":30, '?"':7521, '("?':None, ' "?"':82729, 'space_null':845}
# get ids for the competitors seen
for s in ['("?', ' "?"', '?"', ' ?']:
    ids[s] = tok.encode(s, add_special_tokens=False).ids
print("competitor token ids:", ids)
W_null = lm_head[2921].numpy().astype(np.float64)
comp_ids = [30, 7521, 82729, 27244, 12622]  # ?, ?", ' "?', ' "?', ?,'
comp_ids = [int(x) for x in comp_ids]
print("competitor decodes:", [repr(tok.decode([int(x)])) for x in comp_ids])
W_comp_mean = lm_head[comp_ids].numpy().astype(np.float64).mean(0)
d = W_null - W_comp_mean
d_dir = d / np.linalg.norm(d)
# logit delta per token when adding beta*s*d_dir
def logit_delta(tok_id, beta=1.0):
    return beta * float(np.dot(d_dir, lm_head[int(tok_id)].numpy()))
print("d norm:", np.linalg.norm(d), " per-unit logit delta (beta=1, s=1):")
for t in [2921, 30, 7521, 82729, 27244, 12622, 845, 1, 13, 14]:
    print(f"   {repr(tok.decode([int(t)]))}: {logit_delta(t):.4f}")
```