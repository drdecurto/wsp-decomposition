```python
# Continue skimming code summaries 101-229
import glob, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
codes=sorted(glob.glob(W+'/.kq/code_*.py'), key=lambda p:int(p.split('_')[-1][:-3]))
for p in codes[100:]:
    txt=open(p).read()
    print(os.path.basename(p), '|', txt.split('\n')[0][:150])
```