```python
# Fix the writable path, inspect chat rendering, and build balanced probe samples.
import os, json, random, collections, re, numpy as np, torch
work=os.getcwd()
base='$WSP_ROOT'
print('work',work)
def gold(r): return json.loads(r['gold_response']) if isinstance(r['gold_response'],str) else r['gold_response']
# Recreate split deterministically and save it.
practice=[r for r in rows if r['split']=='practice']
groups=sorted(set(r['group_id'] for r in practice)); rng=random.Random(202503); rng.shuffle(groups)
hold_groups=set(groups[:70]); tune=[r for r in practice if r['group_id'] not in hold_groups]; hold=[r for r in practice if r['group_id'] in hold_groups]
json.dump(sorted(hold_groups),open(work+'/hold_groups.json','w'))
json.dump([r['id'] for r in random.Random(512).sample(hold,512)],open(work+'/hold512_ids.json','w'))
print('tok chat methods',[x for x in dir(tok) if 'chat' in x or 'template' in x])
print('encode special example',tok.encode('{"answer":{"speed_kmh":"').ids)
# Boundary selection already in sel; save it.
json.dump([r['id'] for r,g in sel],open(work+'/n1_ids.json','w'))
# Solved examples with true noninteger rational answers.
def noninteger_answer(r):
    if r['view']=='boundary': return False
    g=gold(r)
    return g.get('status')=='solved' and any(isinstance(x,str) and '/' in x and not x.endswith('/1') for x in g.get('answer',{}).values())
fr=[r for r in tune if noninteger_answer(r)]
frng=random.Random(8716); frng.shuffle(fr)
frac_sel=[]; counts=collections.Counter()
for r in fr:
    if counts[r['language']]>=24: continue
    frac_sel.append(r); counts[r['language']]+=1
    if len(frac_sel)==256: break
json.dump([r['id'] for r in frac_sel],open(work+'/e2_ids.json','w'))
print('sample sizes',len(tune),len(hold),len(frac_sel),'languages',dict(counts),'views',dict(collections.Counter(r['view'] for r in frac_sel)))
for r in frac_sel[:4]: print(r['id'],r['family'],r['view'],gold(r)['answer'],r['gold_response'][:160])
# Show one full gold boundary string andChat template raw rendering options.
print('boundary gold',bnd[0][0]['gold_response'])
print('prompt roles',bnd[0][0]['prompt'])
```