```python
# Hypothesis: the earlier "task8 gram" analysis may identify robust/shared adapter directions; recover its code and meaning before choosing the final edit.
import os, re
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work/.kq'
hits=[]
for f in os.listdir(work):
    if f.startswith('code_'):
        txt=open(os.path.join(work,f), errors='replace').read()
        if 'gram' in txt or 'task8' in txt or 'consensus' in txt or 'no_counterfactual' in txt or 'translated' in txt or 'v3_' in txt or 'v4c' in txt:
            hits.append((f,txt))
for f,txt in hits:
    print('\n=====',f,len(txt))
    print(txt[:2600])
```