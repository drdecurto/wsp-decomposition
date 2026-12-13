```python
# Pass7 prep: 512 fresh practice ids from group_ids not used in gen_1/p128/items16
import random
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
byid={r['id']:r for r in rows}
used=set()
for f in os.listdir('.'):
    if f.endswith('.json') and f.startswith('p'):
        try: used|=set(byid[x]['group_id'] for x in json.load(open(f)) if x in byid)
        except Exception: pass
for f in glob.glob('gen_*.jsonl'):
    for l in open(f):
        x=json.loads(l); i=x.get('id')
        if i in byid: used.add(byid[i]['group_id'])
used|=set(byid[x['id']]['group_id'] for x in items16)
cand=[r for r in rows if r['split']=='practice' and r['group_id'] not in used]
print(len(used), len(cand))
random.seed(7); sel=random.sample(cand,512)
json.dump([r['id'] for r in sel], open('p512_ho.json','w'))
print(pd.Series([r['family'] for r in sel]).value_counts().to_dict() if 'pd' in globals() else None)
```