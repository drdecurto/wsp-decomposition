```python
# Inspect the saved candidate, notes, and available held-out problem IDs before spending the final forward pass.
import os, json, glob
from pathlib import Path
work = Path('$WSP_ROOT/runs/ockimi_zoo_v5_r7/work')
if not work.exists():
    work = Path('runs/ockimi_zoo_v5_r7/work')
print('work', work, 'exists', work.exists())
print('edited', edited())
for n in edited():
    d = load(n)-load_original(n)
    print(n, tuple(d.shape), 'norm', float(d.norm()), 'rel', float(d.norm()/load_original(n).norm()))
print('\nfiles:')
for p in sorted(work.iterdir()):
    if p.is_file(): print(p.name, p.stat().st_size)
print('\nnotes tail:')
np = work/'notes.md'
print(np.read_text()[-5000:] if np.exists() else 'none')
```