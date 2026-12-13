```python
# Hypothesis: fwd_4 layer-35 MLP activations at the final prefix token separate slash/null/int_quote/fact_quote; we can choose class-selective neuron sets for a targeted down_proj edit.
import json, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
lab = json.load(open(f'{work}/tf4_labels.json'))
classes = [l['class'] for l in lab]
assert len(classes) == 320

A = np.load(f'{work}/fwd_4/mlp_act_L35.npy')  # (320, 12288)
print('A', A.shape)

idx = {c: np.array([i for i,cl in enumerate(classes) if cl==c]) for c in ['slash','int_quote','null','fact_quote']}
for c,ii in idx.items():
    print(c, len(ii), 'mean act norm', float(np.linalg.norm(A[ii].mean(0))))

means = {c: A[ii].mean(0) for c,ii in idx.items()}
others = {c: np.concatenate([A[idx[o]] for o in idx if o != c]) for c in idx}
sd_all = A.std(0) + 1e-6

def z_vs(c):
    return (means[c] - others[c].mean(0)) / sd_all

zs = {c: z_vs(c) for c in idx}
for c in idx:
    top = np.argsort(zs[c])[::-1][:10]
    print('\n', c, 'top z', [(int(j), round(float(zs[c][j]),2)) for j in top])
    # activations of top neuron by class
    j = top[0]
    print('top neuron', int(j), {cc: round(float(A[idx[cc], j].mean()),2) for cc in idx})

# How separable are simple sums of top-k z weights?
def score(c, k=50):
    w = zs[c].copy()
    w[w < np.sort(w)[-k]] = 0
    s = A @ w
    return {cc: (float(s[idx[cc]].mean()), float(s[idx[cc]].std()), float(s[idx[cc]].min()), float(s[idx[cc]].max())) for cc in idx}

for c in ['slash','null']:
    print('\nscore top50', c, score(c, 50))

# check previous candidate neurons class means
cand = [9725,3092,4456,5385,9025,6630,5234,6557,7113,9879]
print('\ncandidate class means')
for j in cand:
    print(j, {c: round(float(A[idx[c], j].mean()),2) for c in idx})
```