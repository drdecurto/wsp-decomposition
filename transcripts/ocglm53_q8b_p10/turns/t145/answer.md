```python
import os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
fs=[f for f in os.listdir(W+'/.kq') if f.startswith('code_')]
fs=sorted(fs, key=lambda f:int(re.findall(r'\d+',f)[0]))
# print first comment line of each file to reconstruct the session
for f in fs:
    txt=open(W+'/.kq/'+f).read()
    first=txt.split('\n')[0][:150]
    print(f, '|', first)
```