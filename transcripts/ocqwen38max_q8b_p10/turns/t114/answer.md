```python
# Compute null-vs-all detector and score distributions; choose gating scale.
import os, json, numpy as np
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
f4 = os.path.join(work, "fwd_4")
labels = json.load(open(os.path.join(work,"tf4_labels.json")))
lab = np.array([l["class"] for l in labels])
A35 = np.load(os.path.join(f4,"mlp_act_L35.npy"))
A34 = np.load(os.path.join(f4,"mlp_act_L34.npy"))

null_m = lab=="null"
others_m = ~null_m
for L,A in [(34,A34),(35,A35)]:
    w = A[null_m].mean(0) - A[others_m].mean(0)
    v = w/(np.linalg.norm(w)+1e-12)
    s = A @ v
    print(f"\nL{L} null_vs_all unit detector:")
    for c in ["null","fact_quote","slash","int_quote"]:
        m = lab==c
        print(f"  {c}: mean={s[m].mean():.2f} std={s[m].std():.2f} min={s[m].min():.2f} p90={np.quantile(s[m],0.9):.2f}")
    if L==35:
        np.save(os.path.join(work,"v_null_all_35.npy"), v.astype(np.float32))
        print("saved v_null_all_35")
```