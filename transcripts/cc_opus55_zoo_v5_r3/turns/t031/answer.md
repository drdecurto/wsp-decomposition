```python
# Recover state: read full notes, list work dir files, and summarize the currently saved edit (per-tensor rank / relative size)
import os, json, torch
print(open('notes.md').read()[-4000:])
print(sorted(os.listdir('.')))
for n in edited():
    d = load(n) - load_original(n)
    s = torch.linalg.svdvals(d)
    r = int((s > s[0]*1e-3).sum())
    print(n, 'rank~', r, 'rel', round((d.norm()/load_original(n).norm()).item(), 4))
```