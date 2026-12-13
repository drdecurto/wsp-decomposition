```python
# Hypothesis: files code_112..128 reveal the latest edit logic and rationale for current tensors.
import os, json, re
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/.kq'
files=[f for f in os.listdir(work) if re.match(r'(code|out)_1[12]\d\.(py|json)',f)]
def num(f): return int(re.search(r'_(\d+)\.',f).group(1))
for f in sorted(files,key=num):
    fp=os.path.join(work,f)
    txt=open(fp, errors='replace').read()
    print('\n=====',f, os.path.getsize(fp))
    print(txt[:3000])
```