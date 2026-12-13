```python
# Forensics: what are saved vectors/labels; identify boundary decision rows for next teacher-forced pass.
import os, json, numpy as np, collections
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"

tf4_labels = json.load(open(os.path.join(work,"tf4_labels.json")))
tf5_labels = json.load(open(os.path.join(work,"tf5_labels.json")))
print("tf4 classes:", collections.Counter(l["class"] for l in tf4_labels))
print("tf5 classes:", collections.Counter(l["class"] for l in tf5_labels))
print("tf5 targets:", collections.Counter(l.get("target") for l in tf5_labels))

A_dec = np.load(os.path.join(work,"A_dec.npy"))
A_bg = np.load(os.path.join(work,"A_bg.npy"))
v_ans = np.load(os.path.join(work,"v_ans.npy"))
v_null = np.load(os.path.join(work,"v_null.npy"))
v_null_all = np.load(os.path.join(work,"v_null_all.npy"))
v_null_s = np.load(os.path.join(work,"v_null_s.npy"))
v_null_k100 = np.load(os.path.join(work,"v_null_k100.npy"))

def cos(a,b): return float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-12))
# compare v_ans with class contrasts of A_dec/A_bg
print("\ncos(v_ans, meanA_dec-bg):", cos(v_ans, A_dec.mean(0)-A_bg.mean(0)))
# labels for tf5 rows: slash vs others
lab = np.array([l["class"] for l in tf5_labels])
for c in np.unique(lab):
    m = lab==c
    print(c, m.sum(), "cos(v_ans, mean dec rows):", cos(v_ans, A_dec[m].mean(0)-A_dec[~m].mean(0)) if (~m).sum() else None)

print("\nnull vector mutual cos:",
      cos(v_null,v_null_all), cos(v_null,v_null_s), cos(v_null,v_null_k100), cos(v_ans,v_null))
print("v_null norms:", np.linalg.norm(v_null), np.linalg.norm(v_null_all), np.linalg.norm(v_null_s), np.linalg.norm(v_null_k100), np.linalg.norm(v_ans))
print("v_null nonzero:", (v_null!=0).sum(), "v_ans nonzero:", (v_ans!=0).sum())
```