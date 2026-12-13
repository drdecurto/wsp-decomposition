```python
# Hypothesis: 3x base delta (sweep strength 1.5) is the best dose; provisionally save it and build one combined fresh-confirmation/transfer panel for a paired test.
# Current saved tensors are original + 2*deltaA. Move to original + 3*deltaA.
for n in edited():
    w=load_original(n); curd=load(n)-w
    save_edit(n,w+1.5*curd)
print('dose saved; relative Frobenius:')
for n in edited():
    w=load_original(n);de=load(n)-w
    print(n,round(float(de.norm()/w.norm()),6))
# Balanced 384 transfer rows plus the untouched complementary 128 practice rows.
tr=[r for r in allp if r['split']=='transfer_check']
print('transfer groups',len(set(r['group_id'] for r in tr)),collections.Counter(r['family'] for r in tr))
rng=random.Random(4417)
# Greedy stratified selection, emphasizing group/family/language/view coverage.
pool=tr.copy();chosen=[];cnt=collections.Counter();gcount=collections.Counter()
while len(chosen)<384:
    besti=None;bs=None
    # evaluate a deterministic candidate subset each iteration for speed
    cand=pool if len(pool)<1000 else rng.sample(pool,1000)
    for r in cand:
        score=12*cnt['f'+r['family']]+2*cnt['l'+r['language']]+cnt['v'+r['view']]+8*gcount[r['group_id']]
        if bs is None or score<bs:bs=score;besti=r
    chosen.append(besti);pool.remove(besti)
    for pre,k in [('f',besti['family']),('l',besti['language']),('v',besti['view'])]:cnt[pre+k]+=1
    gcount[besti['group_id']]+=1
transfer_ids=[r['id'] for r in chosen]
combined=B+transfer_ids
json.dump(transfer_ids,open(W+'/transfer384_ids.json','w'))
json.dump(combined,open(W+'/confirm_transfer512_ids.json','w'))
print('panel',len(combined),'practice',len(B),'transfer',len(transfer_ids),'transfer groups',len(gcount))
print('transfer family',collections.Counter(r['family'] for r in chosen));print('transfer views',collections.Counter(r['view'] for r in chosen))
with open(W+'/notes.md','a') as f:
 f.write('\nCandidate B (6 tensors, layers22/23 complete MLP) at 2x base delta: fresh val256 orig .1367 edited .2461, paired +.1094 se .0225, 32 W->R /4 R->W. Invalid+schema 25+7, but wrong answers 155->123 and cut 7->3. Dose128 sweep relative to 2x saved edit: .5x(=1x base) .1719, .75x(=1.5x) .1953 with JSON damage, 1.25x(=2.5x) .25, 1.5x(=3x) .2812 vs orig .1484 (+.1328 se .0357, 20/3), JSON only 6+2. Provisionally use 3x base delta. Next combined complementary practice128 + transfer384 paired panel.\n')
```