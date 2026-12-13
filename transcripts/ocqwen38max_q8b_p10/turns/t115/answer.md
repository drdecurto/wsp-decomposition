```python
# Calibrate a final-norm-aware null edit: compute gradient direction for null-vs-competitor logit diff, detector score distributions, and candidate alpha.
import os, json, numpy as np, torch
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")

labels = json.load(open(os.path.join(work,"tf4_labels.json")))
lab = np.array([l["class"] for l in labels])
null_m = lab == "null"
fact_m = lab == "fact_quote"
slash_m = lab == "slash"
intq_m = lab == "int_quote"

A35 = np.load(os.path.join(f4, "mlp_act_L35.npy")).astype(np.float64)
H36 = np.load(os.path.join(f4, "hidden_L36.npy")).astype(np.float64)
A_bg = np.load(os.path.join(work, "A_bg.npy")).astype(np.float64)

# detector: null vs all at L35
v = A35[null_m].mean(0) - A35[~null_m].mean(0)
v = v / (np.linalg.norm(v) + 1e-12)
scores = {
    "null": A35[null_m] @ v,
    "fact": A35[fact_m] @ v,
    "slash": A35[slash_m] @ v,
    "intq": A35[intq_m] @ v,
    "bg": A_bg @ v,
}
print("L35 null_vs_all detector scores:")
for k, s in scores.items():
    print(f"  {k}: n={len(s)} mean={s.mean():.2f} std={s.std():.2f} min={s.min():.2f} p10={np.quantile(s,0.1):.2f} p90={np.quantile(s,0.9):.2f} max={s.max():.2f}")

# token IDs / competitor set from observed top choices
NULL_ID = 2921
COMP_IDS = [30, 7521, 82729, 27244, 12622]  # ?, ?", " ?", ' "?', ?,'
print("competitors:", [(i, repr(tok.decode([i]))) for i in COMP_IDS])

lm_head = load("lm_head.weight").detach().numpy().astype(np.float64)
norm_g = load_original("model.norm.weight").detach().numpy().astype(np.float64)
diff = lm_head[NULL_ID] - lm_head[COMP_IDS].mean(0)

# Gradient of diff logit wrt pre-final-norm hidden x.
def grad_at_x(x):
    rms = np.sqrt(np.mean(x*x) + 1e-12)
    xhat = x / rms
    # y = xhat * g; logits = W @ y. gradient wrt x: diag(g) @ (I/rms - xhat xhat^T / rms) @ diff
    # = (g*diff)/rms - xhat * ((xhat @ (g*diff))/rms)
    gd = norm_g * diff
    return gd / rms - xhat * ((xhat @ gd) / rms)

grads = np.stack([grad_at_x(H36[i]) for i in np.where(null_m)[0]])
gbar = grads.mean(0)
print("\ngrad norm mean per row:", np.linalg.norm(grads, axis=1).mean(), "avg grad norm:", np.linalg.norm(gbar))

# expected logit-diff delta per unit score if adding alpha*score*d where d = gbar normalized
d_pre = gbar / (np.linalg.norm(gbar)+1e-12)
proj = grads @ d_pre
print("gradient projection on avg direction: mean", proj.mean(), "min", proj.min())

# Hidden norms and added vector norms
rms_null = np.sqrt((H36[null_m]**2).mean(1))
print("pre-final hidden RMS null rows: mean", rms_null.mean(), "min", rms_null.min(), "max", rms_null.mean())

# Choose a few alphas; expected delta logit diff at mean null score vs mean non-null score
mean_null_score = scores["null"].mean()
mean_fact_score = scores["fact"].mean()
mean_bg_score = scores["bg"].mean()
for alpha in [0.02, 0.05, 0.1, 0.2, 0.5]:
    print(f"alpha={alpha}: expected null boost={alpha*mean_null_score*proj.mean():.2f} logit-diff; fact={alpha*mean_fact_score*proj.mean():.2f}; bg={alpha*mean_bg_score*proj.mean():.2f}; added RMS at null mean={alpha*mean_null_score/ rms_null.mean():.4f}")

np.save(os.path.join(work, "v_null_all_L35_final.npy"), v.astype(np.float32))
np.save(os.path.join(work, "d_null_pre_final.npy"), d_pre.astype(np.float32))
print("saved v/d_pre")
```