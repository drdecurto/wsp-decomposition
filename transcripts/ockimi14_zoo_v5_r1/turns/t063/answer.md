```python
# Verify the disjoint confirmation sample and save it for a dose-response replication of the full final-MLP update.
import json, numpy as np
triage_ids=[str(x) for x in triage]
(work/'triage128_ids.json').write_text(json.dumps(triage_ids))
tune128_ids=[str(x) for x in tune_set] if 'tune_set' in globals() else []
print('triage',len(triage_ids),'unique',len(set(triage_ids)))
print('tune_set type/len',type(tune_set),len(tune_set))
print('triage sample',triage_ids[:4])
# Compact outcome inventory from earlier passes.
for p in sorted(work.glob('gen*jsonl')):
    rows=[json.loads(l) for l in p.open()]
    if not rows: continue
    r=rows[0]
    print(p.name, len(rows), 'correct',sum(bool(x.get('correct',x.get('is_correct',False))) for x in rows), 'keys',list(r.keys()))
# Current matrix vs cached full mean and decomposition.
cur=(load('model.layers.39.mlp.down_proj.weight')-load_original('model.layers.39.mlp.down_proj.weight')).numpy()
for label,mat in [('Dm',Dm),('Dclean',Dclean),('Dn',Dn)]:
    if isinstance(mat,np.ndarray) and mat.shape==cur.shape:
        print(label,'reldiff',np.linalg.norm(cur-mat)/np.linalg.norm(cur),'cos',np.sum(cur*mat)/(np.linalg.norm(cur)*np.linalg.norm(mat)))
with (work/'notes.md').open('a') as f:
    f.write('\nRestart: confirmed current full v4c mean down39, rel .0037217. Launching prompt-disjoint triage128 dose sweep alpha 1,2,3,4.\n')
print('ready')
```