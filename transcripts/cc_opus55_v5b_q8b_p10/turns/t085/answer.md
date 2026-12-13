```python
# Pick 128 practice rows from hold groups (spread over groups/languages/views)
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
hs=set(sp['hold'])
cand=[r for r in rows if r['split']=='practice' and r['group_id'] in hs]
rng=np.random.default_rng(7); sel=[cand[i]['id'] for i in rng.choice(len(cand),128,replace=False)]
json.dump(sel,open('sweep_hold_ids.json','w')); print(len(cand), len(set(sel)), collections.Counter(r['view'] for r in cand if r['id'] in set(sel)))
with open('notes.md','a') as f: f.write("- Pass9 sweep (128 tune) of edit3 s0.5-2: ~no change (s2: 13/128 reorder). Cause: hidden_L36 is POST final norm, scaled with rms 3.5 -> ~4-5x too weak. Saved base edit = 2x edit3; pass10 = sweep [1.5,2,3,4] on 128 hold rows (sweep_hold_ids.json).\n")
```