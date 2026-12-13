Next I'll confirm EDIT#3 on new problems. The plan is one paired "both" pass on 256 transfer_check rows (unseen families) and 256 held-out practice rows that weren't used in the earlier sweeps.

```python
# Hypothesis: EDIT#3's held-out gain (+12.5 pts) carries over to unseen families; build a paired confirmation set (256 transfer + 256 fresh held-out practice)
import json, random, collections
W='.'
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
held=set(json.load(open(f'{W}/heldout_gids.json')))
used=set(json.load(open(f'{W}/held_sweep_ids.json')))|set(json.load(open(f'{W}/sweep_ids.json')))|set(json.load(open(f'{W}/probe_ids.json')))
rng=random.Random(7)
def strat(cands,n):
    by=collections.defaultdict(list)
    for r in cands: by[(r['family'],r['view'])].append(r['id'])
    for v in by.values(): rng.shuffle(v)
    out=[];keys=sorted(by)
    while len(out)<n and any(by.values()):
        for k in keys:
            if by[k] and len(out)<n: out.append(by[k].pop())
    return out
tc=strat([r for r in rows if r['split']=='transfer_check'],256)
hp=strat([r for r in rows if r['split']=='practice' and r['group_id'] in held and r['id'] not in used],256)
ids=tc+hp
json.dump(ids,open(f'{W}/confirm_ids.json','w'))
open(f'{W}/notes.md','a').write("\n- run 49: confirm_ids.json = 256 transfer_check + 256 fresh held-out practice (stratified family x view); PASS7 plan: generate both on it with EDIT#3\n")
print(len(tc),len(hp),collections.Counter(r['family'] for r in rows if r['id'] in set(tc)))
```