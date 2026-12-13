```python
# (fixed) build teacher-forced items for the '/'-vs-'.' decision
import json, re, random, collections
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$GROUP/user' if False else '$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
random.seed(2)
cands=[]
for g in G:
    if g['expected_status']!='solved' or g['correct']: continue
    m=pm(g['response'])
    if not m or not m.get('answer'): continue
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); ga=gold['answer']; ma=m['answer']
    if set(ma)!=set(ga): continue
    k=sorted(ga)[0]; mv=F(ma.get(k)); gv=F(ga[k])
    if mv is None or gv is None or gv.denominator==1: continue
    cands.append((abs(float(mv)-float(gv))<=0.03*max(1,abs(float(gv))), g, k, pr, gold))
near=[c for c in cands if c[0]]; far=[c for c in cands if not c[0]]
ctrl=[g for g in G if g['correct'] and g['expected_status']=='solved']
random.shuffle(ctrl)
sel=[c for c in near[:60]]+[c for c in far[:60]]
for g in ctrl[:40]:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if gold['answer']: sel.append((True,g,sorted(gold['answer'])[0],pr,gold))
items=[]
for tag,g,k,pr,gold in sel:
    items.append({'id':g['id'],'completion':'gold','tag':'gold|%s|%s'%(tag,g['id'])})
    mt=g['response']; mre=re.search(r'"%s"\s*:\s*"?(-?[\d.]+)"?'%re.escape(k),mt)
    if not mre: continue
    vstart=mre.start(1); val=mre.group(1)
    ip=val.split('.')[0].split('/')[0]
    items.append({'id':g['id'],'completion':mt[:vstart]+ip,'tag':'intpart|%s|%s'%(tag,g['id'])})
    items.append({'id':g['id'],'completion':mt[:vstart],'tag':'prevalue|%s|%s'%(tag,g['id'])})
json.dump(items,open(WORK+'/tf1_items.json','w'))
print('items',len(items))
print('tags:',dict(collections.Counter(t.split('|')[0] for t in (i['tag'] for i in items))))
est=[len(byid[i['id']]['prompt'][0]['content'])+len(byid[i['id']]['prompt'][1]['content'])+len(i['completion']) for i in items]
print('mean chars %.0f -> est tokens ~%.0f ; total ~%.0f'%(sum(est)/len(est),sum(est)/len(est)*0.4,sum(est)*0.4))
```