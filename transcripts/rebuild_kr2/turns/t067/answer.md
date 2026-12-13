```python
# Inspect preserved per-adapter bases, which should allow an exact deterministic rebuild.
print('allvar structure')
for n in targets:
    d=allvar[n]
    print(n, type(d), list(d.keys()))
    for a,v in list(d.items())[:1]:
        print(' ',a,type(v), [(type(x),tuple(x.shape) if torch.is_tensor(x) else str(x)[:100]) for x in v] if isinstance(v,(tuple,list)) else (list(v.keys()) if isinstance(v,dict) else str(v)[:200]))
print('rep type',type(rep))
if isinstance(rep,dict):
    print('rep keys',list(rep)[:10])
    for k,v in list(rep.items())[:1]: print(k,type(v),str(v)[:500])
print('globals simple values')
for k in ['f','out','total','Wnorm','base_norm2','scale','key','ti','ad','name','n2','i','k','g','j','n','norm']:
    if k in globals():
        v=globals()[k]
        if not torch.is_tensor(v): print(k,repr(v)[:1000])
# release large temporaries that are no longer needed
for k in ['P1','P2','D1','D2','rec','Q','Rf','M','u2','s2','v2','U2','F','R','q','sv']:
    if k in globals(): globals()[k]=None
gc.collect()
print('memory cleanup done')
```