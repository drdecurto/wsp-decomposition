```python
# Read recent code outputs to reconstruct the analysis thread (what was learned from fwd_5/fwd_6 and probes)
import json, os, re
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
nums=sorted([int(re.match(r'out_(\d+)\.json',f).group(1)) for f in os.listdir(W) if re.match(r'out_(\d+)\.json',f)])
print('available:',nums[-25:])
for n in nums[-14:]:
    p=os.path.join(W,f'out_{n}.json')
    s=open(p, errors='replace').read()
    print('='*20,n)
    print(s[:1800])
```