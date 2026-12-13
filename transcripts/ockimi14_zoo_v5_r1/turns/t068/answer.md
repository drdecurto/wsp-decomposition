```python
# Locate persisted candidates and inspect the paired generation records without repeating failed path assumptions.
for p in sorted(work.iterdir()): print(p.name, 'dir' if p.is_dir() else p.stat().st_size)
print('nested runs',list((work/'runs').rglob('*'))[:20] if (work/'runs').exists() else [])
for k in ['candidate_A.json','candidate_B.json','candidate_C.json','dev512_ids.json']:
    print(k,'old-exists',(Path('runs/ockimi14_zoo_v5_r1/work')/k).exists(),'cwd-exists',(work/k).exists())
for p in sorted(work.glob('gen_7*')):
    rows=[json.loads(l) for l in p.open()]
    if rows:
        r=rows[0]
        print('\n',p.name,len(rows),'keys',list(r))
        print('nontext',{k:r.get(k) for k in r if k not in ['text','output','prompt','messages','gold_response']})
        print('text',repr(r.get('text',r.get('output',''))[-300:]))
        break
```