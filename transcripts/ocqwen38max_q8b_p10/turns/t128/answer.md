```python
# Hypothesis: we can build class-selective layer-35 down_proj edits by (1) computing null/slash selector weights from fwd_4 activations and (2) computing RMSNorm-aware residual directions that increase target log-probability at those decision positions.
import json, numpy as np, torch

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'
lab = json.load(open(f'{work}/tf4_labels.json'))
classes = np.array([l['class'] for l in lab])
n = len(lab)
print('n', n)

# show a prefix tail by class
for c in ['slash','null','int_quote','fact_quote']:
    ex = [l for l in lab if l['class']==c][0]
    print('\n', c, 'example prefix_tail:', ex['prefix_tail'][:120], 'target:', repr(ex.get('target')))

A = np.load(f'{work}/fwd_4/mlp_act_L35.npy')
H = np.load(f'{work}/fwd_4/hidden_L36.npy')
print('A', A.shape, 'H', H.shape)

idx = {c: np.where(classes == c)[0] for c in ['slash','null','int_quote','fact_quote']}

# one-vs-rest z weights
mu = A.mean(0); sd = A.std(0) + 1e-6
z = {}
for c in idx:
    m_c = A[idx[c]].mean(0)
    m_o = A[np.concatenate([idx[o] for o in idx if o != c])].mean(0)
    z[c] = (m_c - m_o) / sd

def score_stats(v, name):
    s = A @ v
    out = {}
    for c in idx:
        out[c] = (float(s[idx[c]].mean()), float(s[idx[c]].std()), float(s[idx[c]].min()), float(s[idx[c]].max()))
    print('\nselector', name)
    for c, vals in out.items():
        print(c, 'mean %.2f std %.2f min %.2f max %.2f' % vals)
    return s

# Top-K positive z selectors
for c in ['null','slash']:
    for K in [10, 30, 100]:
        zz = z[c].copy()
        thresh = np.sort(zz)[-K]
        v = np.where(zz >= thresh, zz, 0.0)
        s = score_stats(v, f'{c}_top{K}_raw')
        # normalize so class mean = 1
        v_norm = v / s[idx[c]].mean()
        s2 = A @ v_norm
        print('normalized null/slash mean=1; others:', {o: float(s2[idx[o]].mean()) for o in idx if o != c})

# check single candidate null neuron 7402 and slash 10401
for j in [7402, 12133, 11052, 10401, 4099, 8364]:
    print('\nneuron', j, {c: float(A[idx[c], j].mean()) for c in idx})

# Look at background activation if available
A_bg = np.load(f'{work}/A_bg.npy')
for j in [7402, 12133, 11052, 10401]:
    print('bg neuron', j, 'mean', float(A_bg[:,j].mean()), 'std', float(A_bg[:,j].std()), 'max', float(A_bg[:,j].max()), 'frac>1', float((A_bg[:,j]>1).mean()))
```