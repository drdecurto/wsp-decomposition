```python
# Fix: heldout_groups.json is a list already (json.load used on open file handle twice?) - inspect file kinds.
import json, collections, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['heldout_groups.json','pass1_ids.json','pv_problems.json']:
    p=W+'/'+f
    if not os.path.exists(p): print(f,'MISSING'); continue
    s=open(p).read(200)
    print(f, '->', s[:150])
```

**Output.** heldout_groups.json -> `["f7cbabf7bfb36015bac66940", ...]` (a JSON array). pass1_ids.json -> `["57c6845018d742f72462f60d", ...]`. So both are plain arrays; my earlier error was `json.load(open(...))` where I had already consumed... no — the error was at line 9: `held=set(json.load(open(W+'/heldout_groups.json')))` — that exact pattern worked in run 61. Line 9 in run 62 was `p1=set(json.load(open(W+'/pass1_ids.json')))`? The error "not TextIOWrapper" means json.load got a FILE not a STRING, i.e. I called json.load with the result of open twice — impossible unless... Actually in run 62 I wrote `held=set(json.load(open(W+'/heldout_groups.json')))` — hmm that's normal. UNLESS run 62's line 9 was `json.dump(problems, open(...))` — no, dump with a file handle is fine. The traceback says line 9 in <module> — let me just rewrite carefully with explicit reading.</think>```python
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