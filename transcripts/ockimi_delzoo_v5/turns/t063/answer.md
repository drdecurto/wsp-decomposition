```python
# Hypothesis: compact extraction of saved sweep grades and mask definitions will reveal the best remaining causal direction and preserve state for the last three passes.
import os,json,glob,torch,numpy as np,pandas as pd
work=WORK
print(open(work+'/notes.md').read()[-9000:])
print('\nFILES',[(os.path.basename(f),os.path.getsize(f)) for f in sorted(glob.glob(work+'/*')) if os.path.isfile(f)])
for f in sorted(glob.glob(work+'/*.pt')):
    try:
        x=torch.load(f,map_location='cpu',weights_only=False)
        if isinstance(x,dict):
            print('\nMASK',os.path.basename(f))
            for k,v in x.items():
                if hasattr(v,'shape'):
                    print(k,tuple(v.shape),v.dtype,'sum',int(v.sum()) if v.dtype==torch.bool else '','nonzero',int((v!=0).sum()))
                else: print(k,str(v)[:300])
    except Exception as e: print('ERR',f,e)
print('\nGENERATIONS')
for f in sorted(glob.glob(work+'/gen_*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    print(os.path.basename(f),len(rows),'keys',list(rows[0]),'correct',sum(bool(r.get('correct')) for r in rows))
```