```python
# Read the rest of code_201 (statuspos/ansval cut definitions) and tf7 meta structure
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
s=open(W+'/.kq/code_201.py',errors='replace').read()
print(s[2400:])
tm=json.load(open(W+'/tf7_meta.json'))
print('tags:',collections.Counter(m['tag'] for m in tm))
print('statuspos meta:', [m for m in tm if m['tag']=='statuspos'][:8])
print('ansval meta:', [m for m in tm if m['tag']=='ansval'][:4])
print('missfact meta:', [m for m in tm if m['tag']=='missfact'][:3])
```