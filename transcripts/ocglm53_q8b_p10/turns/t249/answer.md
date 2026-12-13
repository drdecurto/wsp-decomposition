```python
# Find the code that built tf7 (fwd_6 texts) to know exactly what each tag's texts end with
import os, re, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
K=W+'/.kq'
hits=[]
for f in sorted(os.listdir(K)):
    if not f.startswith('code_'): continue
    s=open(os.path.join(K,f),errors='replace').read()
    if 'tf7' in s: hits.append((f,len(s)))
print('files mentioning tf7:',hits)
for f,_ in hits[:3]:
    print('='*25,f)
    print(open(os.path.join(K,f),errors='replace').read()[:3500])
```