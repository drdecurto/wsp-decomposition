```python
import os, torch, json
print(os.listdir('.'))
for f in ['mean_deltas_top8.pt','edited']:
    p=f
    print(f, os.path.exists(p), os.path.getmtime(p) if os.path.exists(p) else '')
md=torch.load('mean_deltas_top8.pt')
print(type(md), list(md.keys()) if hasattr(md,'keys') else '')
import datetime
for f in os.listdir('.'):
    if f.startswith('gen_3') or f.startswith('fwd'): print(f, datetime.datetime.fromtimestamp(os.path.getmtime(f)))
```