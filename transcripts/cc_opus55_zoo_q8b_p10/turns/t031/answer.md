I lost my earlier context and there are no notes, so I'll rebuild state from the work folder first.

```python
# Hypothesis: work folder holds earlier pass results (gen_*/fwd_*) and any scripts; inspect to rebuild state
import os, json, glob
W='runs/cc_opus55_zoo_q8b_p10/work'
for f in sorted(os.listdir(W)):
    p=os.path.join(W,f)
    print(f, os.path.getsize(p) if os.path.isfile(p) else 'DIR:'+str(len(os.listdir(p))))
print([k for k in globals().keys() if not k.startswith('_')][:200])
```