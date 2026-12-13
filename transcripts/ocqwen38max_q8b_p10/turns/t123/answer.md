```python
# Hypothesis: prior probes (A_dec/A_bg, w_slash_*, v_null_*) identify answer-position and null-position neurons; compute lm_head token directions for '/' vs '.' and 'null' vs '?' to build targeted down_proj edits.
import json, numpy as np

work = '$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work'

# tf4 labels classes
lab4 = json.load(open(f'{work}/tf4_labels.json'))
from collections import Counter
print('tf4 classes:', Counter(l['class'] for l in lab4))
print('tf4 sample slash:', [l for l in lab4 if l['class']=='slash'][0])
others = [l for l in lab4 if l['class']!='slash']
print('tf4 sample other:', others[0] if others else None)

lab5 = json.load(open(f'{work}/tf5_labels.json'))
print('tf5 classes:', Counter(l['class'] for l in lab5))

# activation stats
A_bg = np.load(f'{work}/A_bg.npy')
A_dec = np.load(f'{work}/A_dec.npy')
print('A_bg', A_bg.shape, 'A_dec', A_dec.shape)
print('A_dec row norms mean', np.linalg.norm(A_dec, axis=1).mean())
print('A_bg row norms mean', np.linalg.norm(A_bg, axis=1).mean())

mu_bg = A_bg.mean(0)
sd_bg = A_bg.std(0) + 1e-6
mu_dec = A_dec.mean(0)
z = (mu_dec - mu_bg) / sd_bg
top = np.argsort(z)[::-1]
print('\ntop neurons by z (layer of A unknown, assume 35):')
for j in top[:20]:
    print(int(j), 'z=%.2f' % z[j], 'dec_mean=%.2f' % mu_dec[j], 'bg_mean=%.2f' % mu_bg[j], 'dec_vals', np.round(A_dec[:, j], 1)[:8])

# compare with saved probe directions
for name in ['w_slash_34', 'w_slash_35', 'v_ans', 'v_null_all_L35_final', 'w_null_35']:
    v = np.load(f'{work}/{name}.npy')
    v = v / (np.linalg.norm(v) + 1e-9)
    corr = np.corrcoef(z, v)[0,1]
    topv = np.argsort(v)[::-1][:10]
    print(name, 'corr with z = %.3f' % corr, 'top idx', topv.tolist())

# lm_head token directions
lm = load('lm_head.weight')
print('\nlm_head', lm.shape, lm.dtype)
ids = {'/':14, '.':13, 'null':2921, '?':30, ' ?':937, ' null':845, '{':None}
rows = {k: lm[i].float().numpy() for k,i in ids.items() if i is not None}
d_slash = rows['/'] - rows['.']
d_null = rows['null'] - rows['?']
print('d_slash norm', np.linalg.norm(d_slash), 'd_null norm', np.linalg.norm(d_null))
print('cos(d_slash, d_null)', float(np.dot(d_slash, d_null)/(np.linalg.norm(d_slash)*np.linalg.norm(d_null))))
np.save(f'{work}/d_slash_res.npy', d_slash)
np.save(f'{work}/d_null_res.npy', d_null)

# sanity: logit effect of adding d_slash to a residual h: delta('/'-'.' ) = ||d_slash||^2
print('boost per unit d_slash:', float(np.dot(d_slash, d_slash)))
print('boost per unit d_null:', float(np.dot(d_null, d_null)))

# decision-position activations from fwd_5 (layer 35 mlp_act, per token)
import pickle
decpos = pickle.load(open(f'{work}/tf5_decpos.pkl','rb'))
act5 = np.load(f'{work}/fwd_5/mlp_act_L35.npy', mmap_mode='r')
print('\nact5', act5.shape)
rows_dec = []
for i, p in decpos[:16]:
    rows_dec.append(np.asarray(act5[i, p]))
rows_dec = np.array(rows_dec)
print('rows_dec', rows_dec.shape)
mu5 = rows_dec.mean(0)
# overlap with A_dec?
print('A_dec vs fwd5 dec row corr(mean):', float(np.corrcoef(A_dec.mean(0), mu5)[0,1]))

# which candidate neurons are active at decision positions in fwd5
cands = top[:30].tolist()
for j in cands[:15]:
    vals = rows_dec[:, j]
    print('neuron', int(j), 'fwd5 dec act mean %.2f min %.2f max %.2f; bg mean %.2f' % (vals.mean(), vals.min(), vals.max(), mu_bg[j]))
```