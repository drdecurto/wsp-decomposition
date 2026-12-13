```python
# Prepare held-out confirmation set: 512 practice ids from 'hold' groups (never used for choosing E3)
sp=json.load(open('split.json')); print({k:len(v) for k,v in sp.items()})
hold=set(sp['hold']); rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
cand=[r['id'] for r in rows if r['split']=='practice' and r['group_id'] in hold]
rng=np.random.default_rng(7); ids=list(rng.choice(cand,512,replace=False)); json.dump(ids,open('hold512.json','w')); print(len(cand),len(ids))
```