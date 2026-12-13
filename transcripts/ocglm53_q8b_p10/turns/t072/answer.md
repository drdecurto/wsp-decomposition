```python
# Rebuild the 480-row paired prompt-variant experiment with explicit file reading (avoid the json.load bug).
import json, collections, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
held=set(json.loads(open(W+'/heldout_groups.json').read()))
p1=set(json.loads(open(W+'/pass1_ids.json').read()))
p1g=set(P[i]['group_id'] for i in p1)
random.seed(7)
pool=[d for d in P.values() if d['group_id'] not in held and d['group_id'] not in p1g]
by=collections.defaultdict(list)
for d in pool: by[(d['family'], json.loads(d['gold_response'])['status'])].append(d)
sel=[]
for k in sorted(by):
    rows=[d for d in by[k] if d['view']=='base']
    if len(rows)<5: rows=rows+[d for d in by[k] if d['view']!='base'][:5]
    random.shuffle(rows); sel+=rows[:5]
print('selected rows', len(sel), '| views', dict(collections.Counter(d['view'] for d in sel)), '| statuses', dict(collections.Counter(json.loads(d['gold_response'])['status'] for d in sel)))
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
for m,d in zip(meta,sel):
    if m['v']=='A' and m['lang']=='en' and m['family']=='affine':
        print('--- A ---'); print(d['prompt'][-1]['content'][:350])
        print('--- B ---'); print(variantB(d['prompt'][-1]['content'])[-250:])
        break
```

**Output.** selected rows 120 (5 per family×status cell × 24 cells) | views: base 120 | statuses: solved 30, needs_clarification 30, infeasible 30, unbounded 30. rows written: 480. Example A (en, affine, solved): "Solve a*x=b over the reals: a=9, b=76523. Return a unique x, or identify that no unique solution is determined. JSON answer keys: x. JSON facts keys: a, b. Canonical facts units: km, h, Wh, W. Missing facts: null." Example B appends: "Show your computation in the explanation field first, and place the exact answer value in the answer field only after computing it. Output JSON keys in this order: status, facts, explanation, answer." Now run the generation pass: model "original", problems_file pv_problems.json, prompts_file pv_prompts.json. That uses forward pass 3 of 10.