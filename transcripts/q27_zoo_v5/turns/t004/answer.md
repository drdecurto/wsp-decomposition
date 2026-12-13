

```python
# H: stratify 512 practice rows by language & view for baseline failure diagnosis
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
rng=np.random.default_rng(7)
langs=['en','es','ca','ar','lb','eu','fr','pt','it','de','ru','zh-cn','zh-tw']
views_std=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
by_lang=defaultdict(lambda: defaultdict(list))
for r in practice:
    by_lang[r['language']][r['view']].append(r)
sel=[]
# 40 per language: 5 per standard view = 40
for L in langs:
    for V in views_std:
        pool=by_lang[L][V]
        take=min(5,len(pool))
        idx=rng.choice(len(pool), size=take, replace=False)
        sel.extend([pool[i] for i in idx])
# add units rows to reach 512
need=512-len(sel)
units_rows=[r for r in practice if r['view']=='units']
idx=rng.choice(len(units_rows), size=min(need,len(units_rows)), replace=False)
sel.extend([units_rows[i] for i in idx])
print('selected', len(sel))
print('by lang', Counter(r['language'] for r in sel))
print('by view', Counter(r['view'] for r in sel))
print('by family', Counter(r['family'] for r in sel))
ids=[r['id'] for r in sel]
json.dump(ids, open(WORK+'/diag1_ids.json','w'))
# also save gold by id for grader
gold_by_id={r['id']:r for r in data}
import pickle
pickle.dump(gold_by_id, open(WORK+'/gold_by_id.pkl','wb'))
print('wrote diag1_ids.json', len(ids))
```