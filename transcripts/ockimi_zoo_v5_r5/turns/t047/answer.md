```python
# Hypothesis: transfer has a lower optimal dose than practice because 3x damages rectangle facts/status; build a fresh balanced 128-row transfer dose panel.
used=set(transfer_ids)
pool=[r for r in tr if r['id'] not in used]
rng=random.Random(81503); chosen2=[];cnt=collections.Counter();gc=collections.Counter();pool2=pool.copy()
while len(chosen2)<128:
    cand=pool2 if len(pool2)<1200 else rng.sample(pool2,1200)
    best=None;bs=None
    for r in cand:
        score=20*cnt['f'+r['family']]+2*cnt['l'+r['language']]+cnt['v'+r['view']]+6*gc[r['group_id']]
        if bs is None or score<bs:bs=score;best=r
    chosen2.append(best);pool2.remove(best)
    for pre,k in [('f',best['family']),('l',best['language']),('v',best['view'])]:cnt[pre+k]+=1
    gc[best['group_id']]+=1
fresh_transfer128=[r['id'] for r in chosen2]
json.dump(fresh_transfer128,open(W+'/fresh_transfer128_ids.json','w'))
print('n',len(fresh_transfer128),'families',collections.Counter(r['family'] for r in chosen2),'groups',len(gc))
print('views',collections.Counter(r['view'] for r in chosen2));print('languages',collections.Counter(r['language'] for r in chosen2))
with open(W+'/notes.md','a') as f:
 f.write('\n3x base delta paired fresh panel: complementary practice128 .125 -> .3047 (+.1797;24/1); transfer384 .3932 -> .4896 (+.09635;70/33). By transfer family: rectangle .617->.484 (8/25; facts/status regressions), system .539->.867 (48/6), workrate .023->.117 (14/2). Final pass: fresh transfer128 dose sweep at base-delta multipliers 1.5,2,2.5,3,3.75 to choose transfer-safe strength.\n')
```