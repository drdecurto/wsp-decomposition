```python
# Reconstruct the held-out sample and inspect prior generation results to choose a sufficiently powered final paired test.
import os, glob, json, collections, numpy as np
work=os.getcwd()
print('work',work)
print('files', [os.path.basename(x) for x in sorted(glob.glob(work+'/*'))])
print('notes tail:\n'+open(work+'/notes.md').read()[-9000:])
print('selected type/len',type(selected),len(selected))
print('selected first', selected[:2] if isinstance(selected,list) else list(selected.items())[:2])
for fn in sorted(glob.glob(work+'/gen_*.jsonl')):
    rr=[json.loads(x) for x in open(fn)]
    if not rr: continue
    print('\n',os.path.basename(fn),'n',len(rr),'keys',list(rr[0]))
    print('correct',sum(bool(x.get('correct')) for x in rr),'failures',collections.Counter(x.get('failure') for x in rr))
    print('sample',{k:rr[0].get(k) for k in ['id','group_id','family','language','view','correct','failure']})
```