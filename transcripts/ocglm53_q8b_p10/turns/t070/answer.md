```python
# Build the 480-row paired prompt-variant experiment (A original / B key-reorder / C fraction-reminder /
# D reorder+compute) as problems_file + aligned prompts_file for one generation pass on the original model.
import json, collections, random
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d
held=set(json.load(open(W+'/heldout_groups.json')))
p1=set(json.loads(open(W+'/pass1_ids.json')))
p1g=set(P[i]['group_id'] for i in p1)
random.seed(7)
# dev rows (groups not heldout, not in pass1) for clean measurement; stratify by family and gold status
pool=[d for d in P.values() if d['group_id'] not in held and d['group_id'] not in p1g]
print('pool rows', len(pool))
by=collections.defaultdict(list)
for d in pool: by[(d['family'], json.loads(d['gold_response'])['status'])].append(d)
# prefer base view (plain problem) to isolate the mechanism; 5 per family-status cell
sel=[]
for k in sorted(by):
    rows=[d for d in by[k] if d['view']=='base']
    if len(rows)<5: rows=rows+[d for d in by[k] if d['view']!='base'][:5]
    random.shuffle(rows); sel+=rows[:5]
print('selected rows', len(sel), 'views', collections.Counter(d['view'] for d in sel))
# Build user messages. A = original user content.
# B: same, but ask for explanation before answer (key reorder in the requested output).
# C: A + fraction reminder. D: B + compute-first reminder.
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
print('--- example user (A, en, affine) ---')
for m,d in zip(meta,sel):
    if m['v']=='A' and m['lang']=='en' and m['family']=='affine':
        print(d['prompt'][-1]['content'][:400]); print('--- B ---'); print(variantB(d['prompt'][-1]['content'])[-260:]); break
```