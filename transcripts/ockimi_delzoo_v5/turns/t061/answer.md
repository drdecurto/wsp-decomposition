```python
# Hypothesis: reviewing saved masks and all measured pass results will identify whether any candidate has a reliable positive dose-response worth confirming.
import os, json, glob, torch, numpy as np, pandas as pd
work='$WSP_ROOT/runs/ockimi_delzoo_v5/work'
print('cwd files', sorted(os.path.basename(x) for x in glob.glob(work+'/*'))[-80:])
print('\nNOTES\n',open(work+'/notes.md').read()[-8000:])
print('\nEDITED', edited(), 'deleted', deleted_total())
for f in sorted(glob.glob(work+'/*.pt')):
    try:
        x=torch.load(f,map_location='cpu',weights_only=False)
        if isinstance(x,dict):
            desc={k:(tuple(v.shape),int(v.sum()) if v.dtype==torch.bool else None) for k,v in x.items() if hasattr(v,'shape')}
            print(os.path.basename(f),len(x),str(desc)[:600])
        else: print(os.path.basename(f),type(x),str(x)[:300])
    except Exception as e: print(f,e)
print('\nGEN FILES')
for f in sorted(glob.glob(work+'/gen*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    print(os.path.basename(f),len(rows),rows[0].keys())
```