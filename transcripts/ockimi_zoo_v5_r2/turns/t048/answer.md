```python
# Diagnose transfer regressions by family and failure type before deciding whether to reduce or drop the edit.
import json, collections, numpy as np, os, glob
base='$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r2/work'
def lg(name):
    return {r['id']:r for r in map(json.loads,open(base+'/'+name))}
o=lg('gen_transfer-check_original.jsonl'); e=lg('gen_transfer-check_edited.jsonl')
print('per family original -> edited, transitions')
for fam in sorted(set(r['family'] for r in o.values())):
    ids=[i for i in o if o[i]['family']==fam]
    print(fam,sum(o[i]['correct'] for i in ids),'->',sum(e[i]['correct'] for i in ids),'/',len(ids),collections.Counter((o[i]['correct'],e[i]['correct']) for i in ids))
for title,pred in [('repairs',lambda i:not o[i]['correct'] and e[i]['correct']),('regressions',lambda i:o[i]['correct'] and not e[i]['correct'])]:
    ids=[i for i in o if pred(i)]
    print('\n',title,len(ids),'families',collections.Counter(o[i]['family'] for i in ids))
    print('types',collections.Counter((o[i]['view'],o[i]['failure'],e[i]['failure']) for i in ids))
    for i in ids[:12]:
        print(o[i]['family'],o[i]['language'],o[i]['view'],'OLD',o[i]['response'][-100:].replace('\n',' '),'NEW',e[i]['response'][-100:].replace('\n',' '))
```