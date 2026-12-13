```python
# List .kq code files safely and flag those about forward passes
import os, re
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
fs=sorted(os.listdir(K))
def num(f):
    m=re.findall(r'\d+',f); return int(m[0]) if m else 0
fs=sorted(fs,key=num)
print('n files:',len(fs))
for f in fs:
    t=open(os.path.join(K,f)).read()
    hits=[w for w in ['forward','pv_','tf1','tf2','fwd_','gen_','apply_chat','items_file','prompts_file'] if w in t]
    print(f, len(t), 'chars |', hits)
```