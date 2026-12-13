```python
# Hypothesis: choose selector strength by measuring side-effect scores on background activations and expected residual shift; save a first layer-35 down_proj edit for slash/null.
import json, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
A = np.load(f'{work}/fwd_4/mlp_act_L35.npy')
A_bg = np.load(f'{work}/A_bg.npy')
lab = json.load(open(f'{work}/tf4_labels.json'))
classes = np.array([l['class'] for l in lab])
idx = {c: np.where(classes == c)[0] for c in ['slash','null','int_quote','fact_quote']}

v_null = np.load(f'{work}/v_sel_null_L35.npy')
v_slash = np.load(f'{work}/v_sel_slash_L35.npy')
# currently normalized to target mean 1 for top30? check score target
for name,v,c in [('null',v_null,'null'), ('slash',v_slash,'slash')]:
    s = A @ v
    print(name, 'target mean', float(s[idx[c]].mean()), 'others', {o: float(s[idx[o]].mean()) for o in idx if o != c})
    sbg = A_bg @ v
    print(name, 'bg score mean %.2f p90 %.2f p99 %.2f max %.2f' % (sbg.mean(), np.percentile(sbg,90), np.percentile(sbg,99), sbg.max()))

# Maybe use top10 null selector for less fact_quote leakage
sd = A.std(0)+1e-6
def make_selector(c,K=30):
    m_c = A[idx[c]].mean(0)
    m_o = A[np.concatenate([idx[o] for o in idx if o != c])].mean(0)
    zz = (m_c - m_o)/sd
    th = np.sort(zz)[-K]
    v = np.where(zz >= th, zz, 0.0)
    s = A @ v
    v = v / s[idx[c]].mean()
    return v,s

for K in [10,20,30,50]:
    v,s = make_selector('null',K)
    sbg = A_bg @ v
    print('\nnull top',K, {c: float(s[idx[c]].mean()) for c in idx})
    print('bg p90 %.2f p99 %.2f max %.2f' % (np.percentile(sbg,90), np.percentile(sbg,99), sbg.max()))
    # nonzero neurons count
    print('nonzero', int((v!=0).sum()), 'top idx', np.argsort(v)[-5:].tolist())
```