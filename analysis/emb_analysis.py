# Does Theta's latent embedding of a LoRA adapter predict its held-out score / identify its recipe? vs raw-weight baselines.
import sys, json, glob, os, re, numpy as np, torch
from safetensors.numpy import load_file
from scipy.stats import spearmanr
S = "${WSP_ROOT}"; T = S + "/theta"
score = {}
for l in open(T + "/evlora_scores.txt"):
    m = re.match(r"(\S+)\s+pass@1 ([\d.]+)", l)
    if m and m.group(1) != "Qwen3-8B_orig": score[m.group(1).replace("run_", "run:")] = float(m.group(2))
files = {os.path.basename(f)[:-12]: f for f in glob.glob(S + "/wsp/zoo8b/*.safetensors")}
for r in ["rft_self_s1", "rft_selfdup_s1", "rft_teacher_s1", "dpov2_mined", "dpo_onp"]: files["run:" + r] = f"{S}/runs/{r}/adapter_model.safetensors"
names = sorted(n for n in files if n in score)
recipe = lambda n: ("rft" if "rft" in n else "dpo" if "dpo" in n else re.sub(r"(_s\d|_8b_s\d)$", "", n))
print(len(names), "adapters"); print({n: score[n] for n in names})
feats = {}
for size in ["3B", "1B"]:
    E = torch.load(f"{T}/adapter_emb_{size}.pt")
    feats[f"theta{size}_mean"] = np.stack([E[n]["mean"].numpy() for n in names])
    feats[f"theta{size}_modules"] = np.stack([np.concatenate([E[n][k].numpy() for k in sorted(E[n]) if k.startswith("m.")]) for n in names])
rng = np.random.RandomState(0); norms, sketch = [], []
keys = None; H = {}
for n in names:
    sd = load_file(files[n]); sd = {k.replace(".default.", "."): v for k, v in sd.items()}; keys = keys or sorted(sd)
    norms.append([np.linalg.norm(sd[k]) for k in keys]); v = np.zeros(128)
    for k in keys:
        x = sd[k].astype(np.float64).ravel()
        if k not in H: r = np.random.RandomState(abs(hash(k)) % 2**31); H[k] = (r.randint(0, 128, x.size), r.choice([-1.0, 1.0], x.size))
        b, s = H[k]; v += np.bincount(b, weights=s * x, minlength=128)
    sketch.append(v)
feats["raw_factor_norms"] = np.array(norms); feats["raw_countsketch128"] = np.array(sketch)
y = np.array([score[n] for n in names]); rec = [recipe(n) for n in names]
def z(X): X = X - X.mean(0); return X / (X.std(0) + 1e-9)
def loo_ridge(X, lam):
    p = []
    for i in range(len(y)):
        m = np.arange(len(y)) != i; A = z(np.vstack([X[m], X[i:i+1]])); Am, Ai = A[:-1], A[-1]
        w = np.linalg.solve(Am.T @ Am + lam * np.eye(A.shape[1]), Am.T @ (y[m] - y[m].mean())) if A.shape[1] < 600 else Am.T @ np.linalg.solve(Am @ Am.T + lam * np.eye(len(Am)), y[m] - y[m].mean())
        p.append(y[m].mean() + Ai @ w)
    return np.array(p)
def nn(X):
    A = z(X); A = A / np.linalg.norm(A, axis=1, keepdims=True); C = A @ A.T; np.fill_diagonal(C, -9); return C.argmax(1)
res = {}
for f, X in feats.items():
    best = max(((spearmanr(loo_ridge(X, l), y)[0], l) for l in [1, 10, 100, 1000]), key=lambda t: t[0])
    j = nn(X); knn_pred = y[j]
    has_sib = [i for i in range(len(names)) if sum(r == rec[i] for r in rec) > 1]
    sib = np.mean([rec[j[i]] == rec[i] for i in has_sib])
    res[f] = dict(dim=X.shape[1], loo_ridge_spearman_best=round(best[0], 3), best_lambda=best[1],
                  nn1_spearman=round(spearmanr(knn_pred, y)[0], 3), nn1_mae=round(float(np.abs(knn_pred - y).mean()), 3),
                  sibling_nn_acc=round(float(sib), 3), n_with_sibling=len(has_sib))
    print(f, res[f])
print("baseline: predict mean -> MAE %.3f" % np.abs(y - y.mean()).mean(), "; chance sibling acc ~ %.3f" % np.mean([(sum(r == rec[i] for r in rec) - 1) / (len(rec) - 1) for i in has_sib]))
json.dump({"names": names, "scores": y.tolist(), "recipes": rec, "results": res}, open(T + "/emb_analysis.json", "w"), indent=1)
