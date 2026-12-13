```python
# Use fwd_5 all-position activations to assess detector false positives across the full sequence and refine with bg negatives.
import os, json, numpy as np, pickle
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f5 = os.path.join(work, "fwd_5")
meta = json.load(open(os.path.join(f5, "meta.json")))
n_tokens = np.array(meta["n_tokens"])
A_all = np.load(os.path.join(f5, "mlp_act_L35.npy")).astype(np.float64)
H_all = np.load(os.path.join(f5, "hidden_L36.npy")).astype(np.float64)
print("A_all", A_all.shape, "H_all", H_all.shape, "n_tokens", n_tokens)

labels = json.load(open(os.path.join(work, "tf5_labels.json")))
with open(os.path.join(work, "tf5_decpos.pkl"), "rb") as f:
    dec = {int(i): int(p) for i, p in pickle.load(f)}

# decision mask
dec_mask = np.zeros(A_all.shape[:2], bool)
for i in range(A_all.shape[0]):
    dec_mask[i, dec[i]] = True
# valid positions mask (exclude padding)
valid = np.zeros(A_all.shape[:2], bool)
for i in range(A_all.shape[0]):
    valid[i, :n_tokens[i]] = True

A_dec = A_all[dec_mask]
A_valid = A_all[valid]
print("dec positions:", A_dec.shape[0], "valid:", A_valid.shape[0])

labels5 = np.array([l["class"] for l in labels])
# current detector v_null_all from tf4
v = np.load(os.path.join(work, "v_null_all_L35_final.npy")).astype(np.float64)
s_dec = A_dec @ v
s_val = A_valid @ v
print("fwd5 decision scores:", np.round(s_dec, 1))
print("fwd5 all-valid scores: mean %.2f std %.2f min %.2f p99 %.2f p999 %.2f max %.2f" % (
    s_val.mean(), s_val.std(), s_val.min(), np.quantile(s_val, .99), np.quantile(s_val, .999), s_val.max()))
print("count score>20:", (s_val>20).sum(), "score>10:", (s_val>10).sum(), "score>5:", (s_val>5).sum())

# Build refined Fisher detector using decision null rows vs all valid background (leave-one-out-ish simple)
null_dec = np.array([labels[i]["class"] == "null" for i in range(A_all.shape[0])])
# rows: decisions only for null class vs all valid non-decision positions (bg) + non-null decisions
X_pos = A_dec[[labels[i]["class"]=="null" for i in range(len(labels))]]
bg_mask = valid & (~dec_mask)
X_neg = np.concatenate([A_all[bg_mask], A_dec[~np.array([labels[i]["class"]=="null" for i in range(len(labels))])]], axis=0)
# subsample negatives for speed
rng = np.random.default_rng(0)
idx = rng.choice(len(X_neg), size=min(5000, len(X_neg)), replace=False)
X_neg = X_neg[idx]
mu = X_pos.mean(0) - X_neg.mean(0)
# diagonal Fisher
var = np.concatenate([X_pos, X_neg], 0).var(0) + 1e-3
w = mu / var
v2 = w / np.linalg.norm(w)
s_val2 = A_valid @ v2
s_dec2 = A_dec @ v2
print("\nrefined detector: dec scores", np.round(s_dec2,1))
print("valid scores: mean %.2f std %.2f min %.2f p99 %.2f max %.2f" % (s_val2.mean(), s_val2.std(), s_val2.min(), np.quantile(s_val2,.99), s_val2.max()))
print("count>5:", (s_val2>5).sum(), ">10:", (s_val2>10).sum())
np.save(os.path.join(work, "v_null_fisher_L35.npy"), v2.astype(np.float32))
```