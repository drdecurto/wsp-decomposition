```python
import os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
fs=[f for f in os.listdir(W+'/.kq') if f.startswith('code_')]
fs=sorted(fs, key=lambda f:int(re.findall(r'\d+',f)[0]))
print(len(fs), fs[-5:])
for f in fs[-3:]:
    print('='*20, f)
    print(open(W+'/.kq/'+f).read()[:1500])
```