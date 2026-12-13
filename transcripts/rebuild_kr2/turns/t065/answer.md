```python
# Read the saved candidate's own provenance and inspect reconstruction state without large arrays.
info=json.load(open(WORK+'/candidate_svnorm/info.json'))
print('CANDIDATE INFO',json.dumps(info,indent=2))
for k in ['targets','cons','methods','projection_stats','results','numres','quant','exact','vals','rel','statsU','outE','energy','e8']:
    if k in globals():
        v=globals()[k]
        if isinstance(v,dict):
            print(k,'dict keys',list(v.keys())[:20])
            for kk,vv in list(v.items())[:1]: print(' sample',kk,type(vv),str(vv)[:1800])
        else: print(k,type(v).__name__,str(v)[:1800])
print('edited',edited())
```