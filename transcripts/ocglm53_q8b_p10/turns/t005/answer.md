Gold explanations are a fixed terse string. Let me finish the survey and build the pass-1 sample.```python
# Fix survey (explanation types) + build stratified 512-row pass-1 sample from dev groups; save files
import json, random, collections
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
def pg(r):
    try: return json.loads(r['gold_response'])
    except: return None
etc=collections.Counter(type(pg(r).get('explanation')).__name__ for r in rows if pg(r))
print('EXPL TYPES',dict(etc))
exl=collections.Counter(pg(r)['explanation'] if isinstance(pg(r).get('explanation'),str) else 'NONSTR' for r in rows)
print('EXPL VARIANTS',len(exl)); print(exl.most_common(3))
# groups -> split
groups=sorted(set(r['group_id'] for r in rows)); random.seed(0); random.shuffle(groups)
ho=set(groups[:80]); dev=set(groups[80:])
print('GROUPS dev',len(dev),'heldout',len(ho))
TESTV=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
langs=['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']
byvfc=collections.defaultdict(list)
for r in rows:
    if r['view'] in TESTV and r['group_id'] in dev: byvfc[(r['view'],r['family'])].append(r)
sample=[]; li=0
random.seed(1)
for v in TESTV:
    for f in ['affine','energy','mean','product','rate','variance']:
        lst=byvfc[(v,f)]; random.shuffle(lst)
        for k in range(10):
            pref=[r for r in lst if r['language']==langs[li%13]]
            if pref: sample.append(pref[0]); lst.remove(pref[0])
            elif lst: sample.append(lst.pop())
            li+=1
sample=sample[:480]
# add boundary status variety
bst=[r for r in rows if r['view']=='boundary' and r['group_id'] in dev and pg(r) and pg(r)['status']!='needs_clarification']
random.shuffle(bst)
bsample=[]
for s in ['infeasible','unbounded']:
    cand=[r for r in bst if pg(r)['status']==s and r['language'] in ['en','es','ar','ru','zh-cn','de','fr']]
    bsample+=cand[:16]
sample+=bsample
sample=sample[:512]
print('SAMPLE',len(sample))
print('BYVIEW',dict(collections.Counter(r['view'] for r in sample)))
print('BYLANG',dict(sorted(collections.Counter(r['language'] for r in sample).items())))
print('BYFAM',dict(collections.Counter(r['family'] for r in sample)))
print('SAMPLE_STATUS',dict(collections.Counter(pg(r)['status'] for r in sample)))
json.dump([r['id'] for r in sample],open(WORK+'/pass1_ids.json','w'))
json.dump(sorted(ho),open(WORK+'/heldout_groups.json','w'))
open(WORK+'/notes.md','w').write('# notes\n## data\n6 fams (affine,energy,mean,product,rate,variance), 13 langs, 9 views (8 test + units). 200 groups (80 heldout,120 dev). Gold expl = short fixed string. statuses: solved 19071 / needs_clarif 1729 / infeasible 442 / unbounded 429 (all non-solved in boundary view).\n## pass1\n512-row stratified sample saved pass1_ids.json\n')
print('SAVED')
```