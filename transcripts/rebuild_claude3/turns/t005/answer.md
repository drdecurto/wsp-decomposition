```python
# Prepare disjoint held-out groups, inspect boundary/fraction examples, and save paired activation probes.
import random, collections, re, math
practice=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in practice))
rng=random.Random(202503)
rng.shuffle(groups)
hold_groups=set(groups[:70])
tune=[r for r in practice if r['group_id'] not in hold_groups]
hold=[r for r in practice if r['group_id'] in hold_groups]
print('groups',len(groups),'hold rows',len(hold),'tune rows',len(tune))
# Boundary examples with exactly one null fact, spread across languages/families.
bnd=[]
for r in tune:
    if r['view']!='boundary': continue
    g=json.loads(r['gold_response']) if isinstance(r['gold_response'],str) else r['gold_response']
    if list(g.get('facts',{}).values()).count(None)==1:
        bnd.append((r,g))
print('boundary candidates',len(bnd))
for r,g in bnd[:4]:
    print(r['id'],r['language'],r['family'],r['prompt'][1]['content'][:260],json.dumps(g,ensure_ascii=False))
# Select 8 with varied language/family, preferring Latin script for straightforward token alignment.
sel=[]; used=set()
for r,g in bnd:
    key=(r['language'],r['family'])
    if key in used: continue
    if r['language'] not in ['en','es','fr','de','pt','it','ca','eu','lb']: continue
    sel.append((r,g)); used.add(key)
    if len(sel)==8: break
print('selected N1',[(r['id'],r['language'],r['family']) for r,g in sel])
# Save held-out ids for later paired evaluation (exactly 512, stratified by views as much as possible).
hrng=random.Random(512)
hold_sample=hrng.sample(hold,512)
json.dump([r['id'] for r in hold_sample],open(work+'/hold512_ids.json','w'))
json.dump(sorted(hold_groups),open(work+'/hold_groups.json','w'))
json.dump([r['id'] for r,g in sel],open(work+'/n1_ids.json','w'))
# Inspect exact answer values and create a broad fraction-steering sample.
def gold(r): return json.loads(r['gold_response']) if isinstance(r['gold_response'],str) else r['gold_response']
def noninteger_answer(r):
    if r['view']=='boundary': return False
    g=gold(r)
    if g.get('status')!='solved': return False
    vals=list(g.get('answer',{}).values())
    return bool(vals) and any(isinstance(x,str) and '/' in x and not x.endswith('/1') for x in vals)
fr=[r for r in tune if noninteger_answer(r)]
print('fraction candidates',len(fr))
# Stratified sample: cycle languages and views to avoid one problem type dominating the mean direction.
frng=random.Random(8716); frng.shuffle(fr)
frac_sel=[]; counts=collections.Counter()
for r in fr:
    # soft balance by language, but include all families/views
    if counts[r['language']]>=24: continue
    frac_sel.append(r); counts[r['language']]+=1
    if len(frac_sel)==256: break
print('fraction sample',len(frac_sel),'langs',counts,'views',collections.Counter(r['view'] for r in frac_sel))
json.dump([r['id'] for r in frac_sel],open(work+'/e2_ids.json','w'))
print('sample golds',[(r['language'],gold(r)['answer']) for r in frac_sel[:5]])
print('selected saved in',work)
```