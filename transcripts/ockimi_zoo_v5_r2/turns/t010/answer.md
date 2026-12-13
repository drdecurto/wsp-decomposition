```python
# The rank-16 late-layer edit was behaviorally inert at unit strength; prepare a balanced 128-row dose-response subset.
rng=random.Random(811)
sub=rng.sample(selected,128)
json.dump([r['id'] for r in sub],open('sweep128_ids.json','w'))
print(collections.Counter(r['language'] for r in sub),collections.Counter(r['view'] for r in sub))
print('original correct',sum(g['correct'] for g in gen if g['id'] in {r['id'] for r in sub}))
# Quantify changes in wrong-answer formats for late8 to see whether the mechanism moved at all.
g2=[json.loads(x) for x in open('gen_2_edited.jsonl')]
for label,gg in [('orig',gen),('late8',g2)]:
    dec=frac=0; n=0
    for g in gg:
        p=pjson(g['response']); gold=json.loads(rbyid[g['id']]['gold_response'])
        if p and isinstance(p.get('answer'),dict):
            n+=1
            vals=[str(v) for v in p['answer'].values()]
            dec+=any('.' in v for v in vals); frac+=any('/' in v for v in vals)
    print(label,'answers',n,'with decimal',dec,'with slash',frac)
```