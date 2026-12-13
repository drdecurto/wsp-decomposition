```python
import os, re, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
outs=[f for f in os.listdir(W) if f.startswith('out_')]
outs=sorted(outs, key=lambda f:int(re.findall(r'\d+',f)[0]))
print(len(outs), outs[-20:])
```