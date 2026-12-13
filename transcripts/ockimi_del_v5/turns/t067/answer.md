```python
# Inspect the final pairwise all-token attribution calculations and their saved candidate rankings.
import os,json
for i in range(36,46):
    p=f'.kq/code_{i}.py'
    if os.path.exists(p):
        s=open(p).read()
        print('\n### CODE',i,'\n',s[:11000])
        o=f'.kq/out_{i}.json'
        if os.path.exists(o): print('OUT',open(o).read()[:2200])
print('candidate_rankings keys')
cr=json.load(open('candidate_rankings.json'))
print(type(cr), (list(cr)[:20] if isinstance(cr,dict) else len(cr)))
print(str(cr)[:5000])
```