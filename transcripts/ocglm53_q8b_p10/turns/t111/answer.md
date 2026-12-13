```python
# Hypothesis: notes.md may be stale; reconstruct session state from files and kernel vars.
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print(open(W+'/notes.md').read())
print('='*40)
import json
for f in ['probe_meta.json','pv_meta.json','pv2_meta.json','pv2b_meta.json','tf5_meta.json']:
    p=W+'/'+f
    if os.path.exists(p):
        d=json.load(open(p))
        print(f, {k:(v if not isinstance(v,(list,dict)) else (len(v))) for k,v in d.items()})
```