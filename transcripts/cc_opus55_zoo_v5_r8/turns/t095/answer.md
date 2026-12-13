Every practice group came out as "used", which is implausible: some file probably lists the whole practice set. I'll count groups per file to find which lists are real dev/sweep sets.

```python
# hypothesis: some json file lists nearly all ids, inflating 'used'; count groups per file
for f in sorted(glob.glob('*.json')+glob.glob('*/*.json')+glob.glob('gen_*.jsonl')):
    gs=set()
    try:
        if f.endswith('.jsonl'):
            seq=[json.loads(l).get('id') for l in open(f)]
        else:
            d=json.load(open(f)); seq=d if isinstance(d,list) else []
        for x in seq:
            i = x if isinstance(x,str) else (x.get('id') if isinstance(x,dict) else None)
            if i in byid: gs.add(byid[i]['group_id'])
    except Exception as e: pass
    if gs: print(f, len(gs))
print(len({r['group_id'] for r in rows if r['split']=='practice'}))
```