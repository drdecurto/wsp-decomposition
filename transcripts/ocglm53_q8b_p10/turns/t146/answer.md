```python
import os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
fs=[f for f in os.listdir(W+'/.kq') if f.startswith('code_')]
fs=sorted(fs, key=lambda f:int(re.findall(r'\d+',f)[0]))
for f in fs:
    n=int(re.findall(r'\d+',f)[0])
    if n>=100:
        txt=open(W+'/.kq/'+f).read()
        print(f, '|', txt.split('\n')[0][:160])
```