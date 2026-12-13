

The `load(name)` for an edited tensor expects a file named after the tensor in the work dir. Let me inspect how the edits are actually stored.

```python
# Inspect work dir for saved edit files + how save_edit stores them; re-list
import os
WORK = "$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
allfiles = sorted(os.listdir(WORK))
print("n files:", len(allfiles))
# look for tensor-name-like files
import re
tensor_files = [f for f in allfiles if f.startswith('model.layers') or 'weight' in f or f.endswith('.safetensors') or f.startswith('edited')]
print("candidate edit files:", tensor_files[:40])
# maybe they are stored under an 'edited' subfolder
for d in ['edited']:
    dp=os.path.join(WORK,d)
    if os.path.isdir(dp):
        print("subdir", d, "->", os.listdir(dp))
    elif os.path.exists(dp):
        print("subdir", d, "is FILE, size", os.path.getsize(dp))
```