```python
# Reconstruct session state: list work folder, read notes.md fully, find saved edits/summaries
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for root,dirs,files in os.walk(W):
    dirs[:] = [d for d in dirs if d not in ('.','..')]
    lvl = root.replace(W,'').count(os.sep)
    print('  '*lvl + os.path.basename(root) + '/' + f' ({len(files)} files)')
    for f in sorted(files)[:80]:
        p=os.path.join(root,f)
        print('  '*(lvl+1) + f + f' {os.path.getsize(p)}')
print('='*40)
print(open(os.path.join(W,'notes.md')).read())
```
