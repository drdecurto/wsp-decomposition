```python
# Hypothesis: .kq code/output files are the previous session's code; recent files will reveal the plan and current edit rationale.
import os, json
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/.kq'
# sort by number suffix to get recent files
import re
files=os.listdir(work)
def num(f):
    m=re.search(r'_(\d+)\.',f)
    return int(m.group(1)) if m else -1
recent=sorted(files,key=num)[-40:]
for f in recent:
    fp=os.path.join(work,f)
    print('\n=====',f, os.path.getsize(fp))
    try:
        txt=open(fp, errors='replace').read()
        print(txt[:1500])
    except Exception as e:
        print(e)
```