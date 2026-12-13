```python
# Reconstruct the exact current recipe, held-out splits, and prior generation outcomes to design the four remaining causal tests.
import json, glob, os, numpy as np, torch
print('ADAPTERS', ADAPTERS)
for a in ADAPTERS:
    print(a, ZOO_INFO[a].get('description','')[:240])
for fn in ['candidate_A.json','candidate_B.json','candidate_C.json','tune_ids.json','hold_ids.json','dev512_ids.json']:
    p=work/fn
    if p.exists():
        x=json.loads(p.read_text()); print('\n',fn, (str(x)[:1800] if not isinstance(x,list) else f'list n={len(x)} first={x[:5]}'))
print('\nTRIAGE', type(triage), len(triage) if hasattr(triage,'__len__') else '', str(triage)[:500])
print('recipe',recipe)
print('v4',v4)
print('current tensors in mem', {k:tuple(v.shape) for k,v in globals().items() if k in ['Dclean','Dm','Dn','D'] and hasattr(v,'shape')})
print('\nGENERATION FILES')
for p in sorted(work.glob('gen*jsonl')):
    rows=[json.loads(l) for l in p.open()]
    print(p.name,len(rows), 'keys',list(rows[0]) if rows else [])
    if rows:
        print(' sample', {k:rows[0][k] for k in rows[0] if k not in ['text','prompt','messages','output']})
        txt=rows[0].get('text',rows[0].get('output','')); print(' text',repr(txt[:160]))
```