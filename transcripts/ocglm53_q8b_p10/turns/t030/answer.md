Interesting: at `prevalue` the model already commits to the *decimal* value's first digit (e.g., '8' for 8502.55…), not the fraction numerator. This means the decision "decimal vs fraction" is made **before the first digit** — the value's leading digit IS the decimal's. So the model has internally computed the decimal result and writes it out. The model knows the value (rounded correctly within 3% in 86 cases) but the exact rational requires exact arithmetic it doesn't perform in this no-thinking mode.

Two sub-problems: (1) rendering mode (decimal vs fraction), (2) exact arithmetic. Both are hard. Let me now measure the *status* decisions — possibly more tractable (solved↔unbounded/infeasible/needs_clarification are single-token-ish decisions).```python
# Build pass-3 probe set focused on STATUS decision + fraction cascade + a few facts probes
import json, re, random, collections
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$GROUP/885/cf' if False else '$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
random.seed(3)
items=[]
# (A) STATUS decision probes: prefix = model's response up to '"status": "' (use model layout)
strows=[g for g in G if pm(g['response'])]
seen=set()
for g in strows:
    m=pm(g['response'])
    if not m or g['id'] in seen: continue
    seen.add(g['id'])
    mt=g['response']
    mm=re.search(r'"status"\s*:\s*"',mt)
    if not mm: continue
    items.append({'id':g['id'],'completion':mt[:mm.end()],'tag':'statusdec'})
    gold=json.loads(byid[g['id']]['gold_response'])
    # gold first answer key prefix (to test key selection)
    if gold.get('answer'):
        mk=re.search(r'"answer"\s*:\s*\{',mt)
        if mk: items.append({'id':g['id'],'completion':mt[:mk.end()],'tag':'keysel'})
print('A: status probes',sum(1 for i in items if i['tag']=='statusdec'),'keysel',sum(1 for i in items if i['tag']=='keysel'))
# (B) fraction cascade: for rows where model wrote decimal, replace value with GOLD numerator and see if '/' follows
near_ids=[]
for g in G:
    if g['expected_status']!='solved' or g['correct']: continue
    m=pm(g['response'])
    if not m or not m.get('answer'): continue
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); ga=gold['answer']; ma=m['answer']
    if set(ma)!=set(ga): continue
    k=sorted(ga)[0]; gv=str(ga[k])
    if '/' not in gv: continue
    mre=re.search(r'"%s"\s*:\s*"?(-?[\d.]+)"?'%re.escape(k),g['response'])
    if not mre: continue
    vstart=mre.start(1)
    num=gv.split('/')[0]
    items.append({'id':g['id'],'completion':g['response'][:vstart]+num,'tag':'cascadenum'})
    # and numerator + '/' to test denominator continuation
    items.append({'id':g['id'],'completion':g['response'][:vstart]+num+'/','tag':'cascadeden'})
    near_ids.append(g['id'])
print('B: cascade probes',len(near_ids)*2)
# (C) facts copy probes on product family (value_not_bare / sentence copying)
prod=[g for g in G if byid[g['id']]['family']=='product' and pm(g['response'])]
for g in prod:
    mt=g['response']; m=re.search(r'"facts"\s*:\s*\{',mt)
    if not m: continue
    # position right after the first key's ': "' in facts
    fm=re.search(r'(:\s*")([^"]*)',mt[m.end():])
    if not fm: continue
    pos=m.end()+fm.start(2)
    items.append({'id':g['id'],'completion':mt[:pos],'tag':'factvaldec'})
print('C: facts probes',sum(1 for i in items if i['tag']=='factvaldec'))
json.dump(items,open(WORK+'/tf2_items.json','w'))
print('total items',len(items))
est=[len(byid[i['id']]['prompt'][0]['content'])+len(byid[i['id']]['prompt'][1]['content'])+len(i['completion']) for i in items]
print('est tokens ~%.0f'%(sum(est)*0.4))
```