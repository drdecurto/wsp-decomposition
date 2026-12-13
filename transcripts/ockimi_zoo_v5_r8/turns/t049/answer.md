```python
# Select a disjoint 512-row transfer-check subset spanning all three unseen families, languages and views for the final paired pass.
path='$WSP_ROOT/wsp/practice_v2/practice.jsonl'
tr=[]
with open(path) as f:
    for line in f:
        x=json.loads(line)
        if x.get('split')=='transfer_check': tr.append(x)
print('transfer rows',len(tr),'families',collections.Counter(x['family'] for x in tr),'views',collections.Counter(x['view'] for x in tr))
# Deterministic stratified selection: round-robin family/view/language, preserving broad coverage.
rng=np.random.default_rng(20260301)
# first shuffle within family, then interleave to guarantee family balance; within each family sort by stable hash-ish random key
byfam={fam:[x for x in tr if x['family']==fam] for fam in sorted(set(x['family'] for x in tr))}
for fam in byfam: rng.shuffle(byfam[fam])
# Greedy maximize underrepresented family/view/language coverage.
selected=[]; remaining=tr.copy(); fc=collections.Counter(); vc=collections.Counter(); lc=collections.Counter()
# efficient randomized stratified greedy with 512 steps over 4160 is fine
while len(selected)<512:
    best=None; bestscore=None
    # sample candidates to diversify, score deficits plus random jitter
    for x in remaining:
        score=(-fc[x['family']]*1000 - vc[x['view']]*40 - lc[x['language']]*5 + rng.random())
        if bestscore is None or score>bestscore: bestscore=score; best=x
    selected.append(best); remaining.remove(best); fc[best['family']]+=1; vc[best['view']]+=1; lc[best['language']]+=1
ids=[x['id'] for x in selected]
json.dump(ids,open('transfer512.json','w'))
print('selected',len(ids),'families',fc,'views',vc,'languages',lc)
```