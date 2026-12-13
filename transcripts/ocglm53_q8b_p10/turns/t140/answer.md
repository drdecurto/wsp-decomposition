```python
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in sorted(os.listdir(W)):
    p=os.path.join(W,f)
    if os.path.isdir(p):
        print('DIR',f, sorted(os.listdir(p))[:20])
    else:
        print(f, os.path.getsize(p))
```

STRUCTURED_MESSAGING_LEAK_BACKPORT_ANALYSIS