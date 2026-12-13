```python
# Inspect live basis tensors and provenance clues from values/functions/globals before finalizing the exact variant.
for k in ['Qb','Rb','Vout','Ut','Mt','Q','U1','u2','U2','D1','D2','P1','P2','Qb','Ft','Qt','Rt','ut','vt','Uc','Us']:
    v=globals().get(k)
    if torch.is_tensor(v): print(k,tuple(v.shape),v.dtype,'norm',v.norm().item())
print('report dirs candidate metadata',json.load(open(WORK+'/candidate_svnorm/info.json')))
# list all globals names, including any strings containing formulas or output basis
for k,v in list(globals().items()):
    if isinstance(v,str) and (len(v)>20 or k not in ['name','ad','key']): print(k,repr(v)[:2000])
# Inspect names of deleted? function globals for projection_stats/statsU reveal construction context
print('projection_stats globals',list(projection_stats.__globals__.keys()))
# Compare candidate U with all live left-basis candidates (last layer currently in globals)
if 'Uc' in globals() and torch.is_tensor(Uc):
    for k in ['Q','U1','u2','U2','Qb','Vout','Ut','Q']:
        v=globals().get(k)
        if torch.is_tensor(v) and v.ndim==2 and v.shape[0]==Uc.shape[0] and v.shape[1]>=8:
            print('overlap',k,(v[:,:8].T@Uc).pow(2).sum().item()/8)
```