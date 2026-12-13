```python
# Summarize all measured dose-response results and inspect the localized null-gate candidate.
import pandas as pd, math
for f in sorted(glob.glob(work+'/gen_*.jsonl')):
    try:
        rows=[json.loads(x) for x in open(f)]
        if not rows: continue
        ks=list(rows[0])
        ok=[r.get('correct',r.get('is_correct',r.get('ok'))) for r in rows]
        print(os.path.basename(f),len(rows),'keys',ks)
        if ok[0] is not None:
            print('  acc',sum(ok)/len(ok),'length',np.mean([len(tok.encode(r.get('text','')).tokens) if isinstance(r.get('text'),str) else r.get('n_tokens',0) for r in rows]))
        print('  sample',str(rows[0])[:450])
    except Exception as e: print(f,e)
for d in ['candidate_exp1','candidate_exp8','candidate_null32','edited']:
    print('\nDIR',d)
    for p in glob.glob(work+'/'+d+'/*'):
        print(os.path.basename(p),os.path.getsize(p))
print('fwd9 meta',open(work+'/fwd_9/meta.json').read()[:2000])
print('null eval ids',len(json.load(open(work+'/null_eval_ids.json'))))
```