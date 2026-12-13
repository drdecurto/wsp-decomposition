```python
# Inspect the zoo recipes and locate all saved forward artifacts; hypothesis: shared same-seed changes are more reliable than the current negatively scaled candidate.
import os, glob, json
from pathlib import Path
print('ADAPTERS:')
for a in ADAPTERS:
    print(a, '|', ZOO_INFO[a].get('description',''))
print('\nCWD',os.getcwd())
roots=['$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work','$WSP_ROOT/runs/ockimi_zoo_v5_r7/work','.']
for root in roots:
    p=Path(root)
    print('\nROOT',root,'exists',p.exists())
    if p.exists():
        print([x.name for x in p.iterdir()][:50])
print('\nCurrent edit SVD ranks:')
for n in edited():
    d=(load(n)-load_original(n)).float()
    s=torch.linalg.svdvals(d)
    print(n, 'singular>', (s>1e-7).sum().item(), 'top', [round(float(x),5) for x in s[:6]], 'norm',round(float(d.norm()),5))
```