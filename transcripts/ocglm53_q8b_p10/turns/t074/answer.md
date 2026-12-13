```python
# Enlarge the selection for power: 10 solved rows/family (various views/langs, dev groups) + 4 rows per
# family per non-solved status (boundary view) -> 96 problems x 4 variants = 384 rows. Then run pass 3.
import json, collections, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
held=set(json.loads(open(W+'/heldout_groups.json').read()))
random.seed(11)
pool=[d for d in P.values() if d['group_id'] not in held]
by=collections.defaultdict(list)
for d in pool: by[(d['family'], json.loads(d['gold_response'])['status'])].append(d)
sel=[]
for k in sorted(by):
    fam,st=k
    rows=by[k]
    if st=='solved':
        random.shuffle(rows); sel+=rows[:10]
    else:
        rows=[d for d in rows if d['view']=='boundary']; random.shuffle(rows); sel+=rows[:4]
print('selected problems', len(sel), '| statuses', dict(collections.Counter(json.loads(d['gold_response'])['status'] for d in sel)),
      '| views', dict(collections.Counter(d['view'] for d in sel)), '| langs', len(set(d['language'] for d in sel)))
def variantB(u):
    return u.rstrip()+'\nShow your computation in the explanation field first, and place the exact answer value in the answer field only after computing it. Output JSON keys in this order: status, facts, explanation, answer.'
def variantC(u):
    return u.rstrip()+'\nEvery numeric value in answer must be an exact rational written as "p/q" (or an integer), never a decimal.'
def variantD(u):
    return u.rstrip()+'\nFirst compute the result in the explanation field, then copy that exact value into the answer field. Every numeric value must be an exact rational "p/q" (or an integer), never a decimal. Output JSON keys in this order: status, facts, explanation, answer.'
problems=[]; prompts=[]; meta=[]
for d in sel:
    u=d['prompt'][-1]['content']
    for name,fn in [('A',lambda x:x),('B',variantB),('C',variantC),('D',variantD)]:
        problems.append(d['id']); prompts.append(fn(u)); meta.append({'id':d['id'],'v':name,'family':d['family'],'status':json.loads(d['gold_response'])['status'],'lang':d['language'],'view':d['view']})
json.dump(problems, open(W+'/pv_problems.json','w'))
json.dump(prompts, open(W+'/pv_prompts.json','w'), ensure_ascii=False)
json.dump(meta,   open(W+'/pv_meta.json','w'), ensure_ascii=False)
print('rows written:', len(problems))
```