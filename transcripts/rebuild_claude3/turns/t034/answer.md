```python
# Inspect recovered probe metadata and saved tensors; these should reveal the exact activation readout and neuron statistics used for E2/N1.
import os, json, glob
for d in ['edited','fwd_1','.kq']:
    print('\nDIR',d)
    for root,dirs,files in os.walk(d):
        for f in files:
            p=os.path.join(root,f)
            print(p,os.path.getsize(p))
for f in ['probe_plan.json','probe_meta.json','e2_ids.json','n1_ids.json','hold_groups.json']:
    print('\nFILE',f)
    obj=json.load(open(f))
    if isinstance(obj,dict):
        print('keys',list(obj)[:50])
        print(json.dumps(obj,ensure_ascii=False)[:7000])
    else:
        print('len',len(obj),'head',obj[:8])
```