```python
# Hypothesis: .kq is a directory with saved edits; inspect it.
import os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for d in ['.kq','edited']:
    print('==',d, os.listdir(W+'/'+d))
    for f in os.listdir(W+'/'+d):
        p=os.path.join(W,d,f)
        print('  ',f, os.path.getsize(p) if os.path.isfile(p) else 'dir:'+str(len(os.listdir(p))))
print('gen1_responses.json:', open(W+'/gen1_responses.json').read()[:300])
```