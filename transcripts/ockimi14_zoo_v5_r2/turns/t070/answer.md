```python
# Hypothesis: the cached per-tensor deltas are the exact candidate-3 recipe means and can be verified by their norms, ranks, and relationship to the saved rank-1 components.
for n,d in deltas.items():
    print(n,tuple(d.shape),d.dtype,'norm',float(d.float().norm()),'max',float(d.abs().max()))
    if n in edited():
        cur=load(n)-load_original(n)
        print(' current dot cosine',float((d.float().ravel()@cur.float().ravel())/(d.float().norm()*cur.float().norm())),'current norm',float(cur.norm()))
print('mean_delta signature',mean_delta.__code__.co_varnames,mean_delta.__code__.co_consts)
# Look for cached candidate3-specific variables and notebook code-history variables.
print('global names', [k for k in globals() if not k.startswith('_')][-100:])
print('history vars', [k for k in globals() if k in ['_ih','In','Out','_oh']])
```