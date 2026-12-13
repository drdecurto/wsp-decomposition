```python
# Recover prior analysis: list .kq code files, print those related to forward passes / pv variants / tf items
import os, re
K='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work/.kq'
fs=sorted(os.listdir(K), key=lambda f:int(re.findall(r'\d+',f)[0]))
print('n code files:',len(fs))
for f in fs:
    t=open(os.path.join(K,f)).read()
    hits=[w for w in ['forward','pv_','tf1','tf2','fwd_','gen_','apply_chat','items_file','prompts_file'] if w in t]
    print(f, len(t), 'chars |', hits)
```