```python
# Hypothesis: remaining .kq outputs (118-128) reveal final plan; read them fully.
import os, json, re
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/.kq'
for n in range(116,129):
    for pre in ['code','out']:
        f=f'{pre}_{n}.json' if pre=='out' else f'{pre}_{n}.py'
        fp=os.path.join(work,f)
        if os.path.exists(fp):
            txt=open(fp, errors='replace').read()
            print('\n=====',f, len(txt))
            print(txt[:2500])
```