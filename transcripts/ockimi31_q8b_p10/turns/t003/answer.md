```python
# Build a stratified diagnostic set over the three test families, and record practice structure.
work=os.getcwd(); print('work',work)
byfam=collections.defaultdict(list)
for r in rows: byfam[r['family']].append(r)
for f,rs in byfam.items():
 print('\n',f,len(rs),'groups',len(set(r['group_id'] for r in rs)))
 for r in rs[:2]: print(r['language'],r['view'],r['prompt'][1]['content'][:180],r['world'],r['gold_response'][:180])
# all group counts and view/lang coverage
print('views',collections.Counter(r['view'] for r in rows))
# target rate=journeys, product=planning, mean likely interest? print examples all
rng=np.random.default_rng(731)
target=[r for r in rows if r['family'] in ['rate','product','mean']]
groups=list(set(r['group_id'] for r in target)); print('target groups',len(groups))
# random sample 512 rows, stratified roughly by family and view/lang by selecting groups then rows
sel=rng.choice(len(target),size=min(512,len(target)),replace=False)
diag=[target[i] for i in sel]
json.dump([r['id'] for r in diag],open('diag_ids.json','w'))
# fixed disjoint confirm selection among remaining, stratified random
remain=[r for r in target if r['id'] not in set(x['id'] for x in diag)]
confirm=list(rng.choice(remain,size=min(512,len(remain)),replace=False))
json.dump([r['id'] for r in confirm],open('confirm_ids.json','w'))
print('diag',collections.Counter((r['family'],r['view']) for r in diag))
open('notes.md','w').write('# Notes\n\nInitial diagnostic: 512 random rows from target families rate/product/mean. Held out separate confirm_ids.json (disjoint rows; will refine to group holdout).\n')
print('edited',os.listdir('edited'))
```