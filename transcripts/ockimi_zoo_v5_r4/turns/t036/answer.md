```python
# Hypothesis: existing teacher-forced activations can localize the late-MLP features responsible for the long localized explanations and malformed suffixes without spending a pass.
import json, os, glob, numpy as np, pandas as pd, torch
for f in ['fwd_5','fwd_6']:
 print('\n',f, os.listdir(f)); print(open(f+'/meta.json').read()[:4000])
 for x in glob.glob(f+'/*.npy'):
  a=np.load(x,mmap_mode='r'); print(os.path.basename(x),a.shape,a.dtype)
print('\nTF item heads')
for f in ['tf_baseline_items.json','tf_transfer_items.json']:
 x=json.load(open(f)); print(f,type(x),len(x),str(x[:1])[:600])
# Compact correctness/length by view and family
for name,d in [('orig',O),('edit',E)]:
 print(name,'by view',d.groupby('view').correct.agg(['mean','count']).round(3).to_dict()['mean'])
 print(name,'by family',d.groupby('family').correct.mean().round(3).to_dict())
```