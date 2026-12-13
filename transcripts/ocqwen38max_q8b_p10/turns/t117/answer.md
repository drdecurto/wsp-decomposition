```python
# Finalize null edit: recalibrate for the Fisher detector, pick a conservative alpha, estimate perturbation and logit delta.
import os, json, numpy as np, torch, pickle
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f5 = os.path.join(work, "fwd_5")
f4 = os.path.join(work, "fwd_4")

# Fisher detector (unit) saved earlier
v = np.load(os.path.join(work, "v_null_fisher_L35.npy")).astype(np.float64)
v = v / (np.linalg.norm(v)+1e-12)

# decision activations + labels from fwd5 (null rows)
A_all = np.load(os.path.join(f5, "mlp_act_L35.npy")).astype(np.float64)
H_all = np.load(os.path.join(f5, "hidden_L36.npy")).astype(np.float64)
labels = json.load(open(os.path.join(work, "tf5_labels.json")))
with open(os.path.join(work, "tf5_decpos.pkl"), "rb") as f:
    dec = {int(i): int(p) for i, p in pickle.load(f)}

null_idx = [i for i,l in enumerate(labels) if l["class"]=="null"]
print("null decision indices:", null_idx)
X_null = np.stack([A_all[i, dec[i]] for i in null_idx])   # null decision activations
H_null = np.stack([H_all[i, dec[i]] for i in null_idx])    # pre-final-norm hidden at decision
s_null = X_null @ v
print("null decision scores (fisher):", np.round(s_null,1))

# Gradient direction for null-vs-competitor at the null decision hidden states
lm_head = load("lm_head.weight").detach().numpy().astype(np.float64)
norm_g = load_original("model.norm.weight").detach().numpy().astype(np.float64)
NULL_ID = 2921
COMP_IDS = [30, 7521, 82729, 27244, 12622]
diff = lm_head[NULL_ID] - lm_head[COMP_IDS].mean(0)

def grad_at_x(x):
    rms = np.sqrt(np.mean(x*x) + 1e-12)
    xhat = x / rms
    gd = norm_g * diff
    return gd / rms - xhat * ((xhat @ gd) / rms)

grads = np.stack([grad_at_x(H_null[i]) for i in range(len(null_idx))])
gbar = grads.mean(0)
d_pre = gbar / (np.linalg.norm(gbar)+1e-12)
proj = grads @ d_pre
print("grad norm:", np.linalg.norm(gbar), "proj on d_pre:", np.round(proj,1))

# Background score distribution (exclude decisions)
meta = json.load(open(os.path.join(f5, "meta.json")))
n_tokens = np.array(meta["n_tokens"])
valid = np.zeros(A_all.shape[:2], bool)
for i in range(A_all.shape[0]): valid[i,:n_tokens[i]] = True
dec_mask = np.zeros(A_all.shape[:2], bool)
for i in range(A_all.shape[0]): dec_mask[i, dec[i]] = True
bg = A_all[valid & ~dec_mask]
s_bg = bg @ v
print("\nbg score (fisher): mean %.2f std %.2f min %.2f p99 %.2f p999 %.2f max %.2f" % (
    s_bg.mean(), s_bg.std(), s_bg.min(), np.quantile(s_bg,.99), np.quantile(s_bg,.999), s_bg.max()))
print("bg count >10:", (s_bg>10).sum(), ">20:", (s_bg>20).sum(), ">30:", (s_bg>30).sum(), "of", len(s_bg))

# calibration: logit_diff_delta = alpha * score * proj_mean
pmean = proj.mean()
rms_null = np.sqrt((H_null**2).mean(1)).mean()
print("\nrms_null pre-final:", rms_null)
for alpha in [0.01, 0.02, 0.05]:
    ld = alpha * s_null * pmean
    add_rms = alpha * s_null / rms_null
    print(f"alpha={alpha}: logit_diff null={np.round(ld,1)}; added RMS={np.round(add_rms,3)}; bg p999 score={np.quantile(s_bg,.999):.1f} -> logit={alpha*np.quantile(s_bg,.999)*pmean:.1f}")
```