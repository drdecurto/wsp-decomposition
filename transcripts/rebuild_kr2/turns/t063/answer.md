```python
# Inspect only compact metadata and preserved reconstruction variables.
for f in sorted(glob.glob(WORK+'/*.json')):
    bn=os.path.basename(f)
    if bn.endswith('_ids.json') or bn in ['confirm256.json','dose128.json']: continue
    x=json.load(open(f))
    print('\nFILE',bn, 'type',type(x).__name__)
    if isinstance(x,dict):
        print('keys',list(x))
        print(json.dumps(x,indent=2)[:3500])
    else: print('len',len(x),'first',str(x[:1])[:500])
for d in ['edited','candidate_svnorm']:
    print('\nDIR',d)
    for f in glob.glob(WORK+'/'+d+'/*'): print(os.path.basename(f),os.path.getsize(f))
print('\nPRESERVED VARIABLES')
for k in ['targets','cons','methods','projection_stats','results','numres','quant','exact','vals','rel','statsU','outE','energy','e8']:
    if k in globals():
        v=globals()[k]
        try: print(k, type(v), str(v)[:2500])
        except: pass
```