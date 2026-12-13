```python
# Hypothesis: a balanced 128-prompt subset preserves baseline failure composition for a dose-response sweep of the late-MLP edit.
baseline_sel=[byid[i] for i in json.load(open(WORK+'/baseline_ids.json'))]
# deterministic stratified selection across families/views/languages, excluding units for balanced core plus 4 units
sub=[]
for fam in sorted(set(r['family'] for r in baseline_sel)):
    pool=[r for r in baseline_sel if r['family']==fam and r['view']!='units']
    # greedy maximize language/view coverage
    chosen=[];lc=collections.Counter();vc=collections.Counter()
    remaining=pool[:]
    target=20 if fam!='energy' else 20
    while len(chosen)<target and remaining:
        r=min(remaining,key=lambda x:(lc[x['language']],vc[x['view']],x['id']))
        chosen.append(r);remaining.remove(r);lc[r['language']]+=1;vc[r['view']]+=1
    sub+=chosen
# 120 plus 8 units balanced languages
units=sorted([r for r in baseline_sel if r['view']=='units'],key=lambda r:r['id'])[:8]
sub+=units
json.dump([r['id'] for r in sub],open(WORK+'/sweep128_ids.json','w'))
print('n',len(sub),'families',collections.Counter(r['family'] for r in sub),'views',collections.Counter(r['view'] for r in sub),'langs',collections.Counter(r['language'] for r in sub))
print('baseline acc',np.mean([next(g['correct'] for g in gen if g['id']==r['id']) for r in sub]),'failures',collections.Counter(next(g['failure'] for g in gen if g['id']==r['id']) for r in sub))
```