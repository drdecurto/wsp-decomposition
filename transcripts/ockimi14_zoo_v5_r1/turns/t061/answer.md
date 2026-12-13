```python
# Inspect persisted notes, current edit, and available evaluation artifacts before spending remaining passes.
from pathlib import Path
import os, json, glob
work=Path('$WSP_ROOT/runs/ockimi14_zoo_v5_r1/work')
if not work.exists():
    work=Path('runs/ockimi14_zoo_v5_r1/work')
print('WORK',work, work.exists())
print((work/'notes.md').read_text()[-9000:])
print('\nFILES', [p.name for p in work.iterdir()][:80])
print('EDITED', edited())
for n in edited():
    d=load(n)-load_original(n); o=load_original(n)
    print(n, 'shape',tuple(d.shape),'norm',float(d.norm()),'rel',float(d.norm()/o.norm()),'max',float(d.abs().max()))
print('GLOBALS', [k for k in globals().keys() if not k.startswith('_')][-80:])
```