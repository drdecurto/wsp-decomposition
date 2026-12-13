```python
# Hypothesis: fwd_4 last-position MLP activations separate slash/null classes; compute class-contrast detector directions and candidate layer scores.
import os, json, numpy as np, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")
labels = json.load(open(os.path.join(work, "tf4_labels.json")))
lab = np.array([l["class"] for l in labels])
N = len(labels)

acts = {}
for L in [26,28,30,32,34,35]:
    fn = os.path.join(f4, f"mlp_act_L{L}.npy")
    if os.path.exists(fn):
        acts[L] = np.load(fn)
hids = {}
for L in [28,30,32,34,35,36]:
    fn = os.path.join(f4, f"hidden_L{L}.npy")
    if os.path.exists(fn):
        hids[L] = np.load(fn)

def mean_score_stats(A, pos_mask, neg_mask):
    f = A[pos_mask].mean(0) - A[neg_mask].mean(0)
    fn = f / (np.linalg.norm(f)+1e-12)
    s = A @ fn
    pm, nm = s[pos_mask].mean(), s[neg_mask].mean()
    sep = (pm-nm)/(s.std()+1e-12)
    # simple AUC-ish by threshold midpoint
    thr = (pm+nm)/2
    acc = ((s[pos_mask]>thr).mean() + (s[neg_mask]<thr).mean())/2
    return sep, acc, s

print("class counts", collections.Counter(lab))
for task, pos, negs in [("slash_vs_int", ["slash"], ["int_quote"]),
                        ("slash_vs_all", ["slash"], ["int_quote","fact_quote","null"]),
                        ("null_vs_fact", ["null"], ["fact_quote"]),
                        ("null_vs_all", ["null"], ["fact_quote","int_quote","slash"])]:
    pos_mask = np.isin(lab, pos)
    neg_mask = np.isin(lab, negs)
    print("\nTASK", task, "pos", pos_mask.sum(), "neg", neg_mask.sum())
    for L,A in acts.items():
        sep, acc, s = mean_score_stats(A, pos_mask, neg_mask)
        print(f"  L{L} sep={sep:.2f} acc={acc:.3f} pos_mean={s[pos_mask].mean():.2f} neg_mean={s[neg_mask].mean():.2f}")
```