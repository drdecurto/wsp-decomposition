```python
print('dirs')
for d in ['edited','candidate_svnorm']:
    print(d,[(os.path.basename(f),os.path.getsize(f)) for f in glob.glob(WORK+'/'+d+'/*')])
print('remaining metrics')
for bn in ['quant_metrics.json','truncated_consensus.json','variant_metrics.json','variant_metrics2.json']:
    x=json.load(open(WORK+'/'+bn)); print('\n',bn,list(x) if isinstance(x,dict) else type(x)); print(json.dumps(x)[:4000])
print('variables')
for k in ['targets','cons','methods','projection_stats','results','numres','quant','exact','vals','rel','statsU','outE','energy','e8']:
    if k in globals():
        v=globals()[k]; print(k,type(v).__name__,str(v)[:1400])
print('edited()',edited())
```