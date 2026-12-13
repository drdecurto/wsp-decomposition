```python
# Recon the work folder: inventory + full notes + any analysis scripts left by the earlier session
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
entries=sorted(os.listdir(W))
for f in entries:
    p=os.path.join(W,f)
    print(('DIR  ' if os.path.isdir(p) else 'file ')+f, ('' if os.path.isdir(p) else str(os.path.getsize(p))+'B'))
print('='*30, 'notes.md')
print(open(os.path.join(W,'notes.md')).read())
for f in entries:
    if f.endswith('.py'):
        print('='*30, f)
        print(open(os.path.join(W,f)).read()[:2500])
```