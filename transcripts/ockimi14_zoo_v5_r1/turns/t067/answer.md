```python
# Restore the previously promising eight-tensor consensus edit exactly, then test it on the disjoint triage sample.
from pathlib import Path
work=Path('$WSP_ROOT/wsp/runs/ockimi14_zoo_v5_r1/work')
print('work files',sorted(p.name for p in work.iterdir()))
for p in sorted((work/'candidate_A_tensors').iterdir()):
    print('A tensor file',p.name,p.stat().st_size)
print('recent gens',sorted(p.name for p in work.glob('gen_7*')))
for p in sorted(work.glob('gen_7*')):
    rows=[json.loads(l) for l in p.open()]
    print(p.name,len(rows),'keys',list(rows[0]) if rows else [])
    if rows:
        r=rows[0]; print({k:r.get(k) for k in r if k not in ['text','output','prompt','messages']}); print(repr(r.get('text',r.get('output',''))[-300:]))
        break
# Rebuild A from three-seed means if no exact cached tensor loader is evident.
A_names=[x['name'] for x in json.loads((work/'candidate_A.json').read_text())['tensors']]
print('A names',A_names)
for n in edited(): drop_edit(n)
for n in A_names:
    ds=[adapter_delta(a,n) for a in ['sftv4c_14b_s1','sftv4c_14b_s2','sftv4c_14b_s3']]
    dm=sum(ds)/3
    save_edit(n,load_original(n)+dm)
    print(n,'rank<=48','rel',float(dm.norm()/load_original(n).norm()),'dnorm',float(dm.norm()))
print('edited',edited())
```