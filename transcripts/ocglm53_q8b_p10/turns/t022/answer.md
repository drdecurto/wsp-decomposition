Now the failure taxonomy is fully clear:

**Failure breakdown (512 rows, 15.8% correct):**
1. **wrong_answer ~308**: mostly correct *approach* but broken arithmetic on large numbers (products like 1811*66, long division, cubes of 3-digit numbers) plus rounded-decimal output instead of exact fractions. The model writes the right formula in the explanation but computes wrong.
2. **wrong_facts ~61**: mostly non-bare values ("x + y = 46" instead of "46"; units attached; whole sentence) — a copying/formatting failure.
3. **wrong_status ~48**: mostly (solved→unbounded 25) and (unbounded→infeasible 10), plus variance convention omissions.
4. small: cut_at_max 9, invalid_json 4.

The most mechanistically tractable and highest-volume target: **the model computes the value correctly in ~1/3 of wrong_answer cases (86/512 rows within 3%) but renders rounded decimals**. This is an output-formatting decision at the moment of writing the answer value: after emitting `"` + digits, at the position where it should emit `/`, it instead emits `.`.

Let me verify with teacher forcing where exactly the divergence happens: at the answer-value position, does the model put mass on `/` or `.`? Let me prepare the teacher-forced pass with crafted completions that end right at the decision point.```python
# Build teacher-forced items: gold completions + prefix completions ending at the '/' vs '.' decision point
import json, collections, re, random
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
from fractions import Fraction
random.seed(2)
# choose target problems: solved-expected rows where model's first answer value differs from gold
cands=[]
for g in G:
    if g['expected_status']!='solved' or g['correct']: continue
    m=pm(g['response'])
    if not m or not m.get('answer'): continue
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); ga=gold['answer']; ma=m['answer']
    if set(ma)!=set(ga): continue
    k=list(ga)[0]; mv=F(ma.get(k)); gv=F(ga[k])
    if mv is None or gv is None: continue
    den = gv.denominator if gv is not None else 1
    cands.append((abs(float(mv)-float(gv))<=0.03*max(1,abs(float(gv))), den!=1, g, k, pr, gold))
near=[c for c in cands if c[0] and c[1]]; far=[c for c in cands if not c[0] and c[1]]
print('near(3%,nonint gold):',len(near),'far(nonint gold):',len(far))
# pick 60 near + 60 far + 40 correct-control + 20 int-answer control
sel=[c for c in near[:60]]+[c for c in far[:60]]
ctrl=[g for g in G if g['correct'] and g['expected_status']=='solved']
random.shuffle(ctrl); selc=[]
for g in ctrl[:40]:
    pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if gold['answer']: selc.append((True,True,g,list(gold['answer'])[0],pr,gold))
sel=sel+selc
print('selected items:',len(sel))
# Build completions:
# A) "gold" full gold response
# B) prefix ending right before the first answer-value char: model JSON layout "  \"key\": \"VALUE"
#    use the MODEL's own response layout to be in-distribution: model_text up to and including '  "k": "'
# C) prefix ending after the integer part of the value: model_text up to the first '.'/'/' of the value
items=[]
for tag,g,k,pr,gold in sel:
    items.append({'id':g['id'],'completion':'gold','tag':'gold|%s|%s'%(tag,g['id'])})
    mt=g['response']
    # find the answer value start in model's text
    mre=re.search(r'"%s"\s*:\s*"?(-?[\d.]+)"?'%re.escape(k),mt)
    if not mre: continue
    vstart=mre.start(1)
    val=mre.group(1)
    cut_dec=mt[:vstart]  # before any char of the value
    # int part = digits before '.' or '/'
    ip=val.split('.')[0].split('/')[0]
    items.append({'id':g['id'],'completion':cut_dec+ip,'tag':'intpart|%s|%s'%(tag,g['id'])})
    # also a prefix ending right before value (after the opening quote)
    items.append({'id':g['id'],'completion':cut_dec,'tag':'prevalue|%s|%s'%(tag,g['id'])})
print('items built:',len(items),'(expect ~3x160)')
json.dump(items,open(WORK+'/tf1_items.json','w'))
# token estimate: prompt+completion lengths
est=[]
for it in items[:50]:
    r=byid[it['id']]; est.append(len(r['prompt'][0]['content'])+len(r['prompt'][1]['content'])+len(it['completion']))
print('approx char len prompt+completion mean %.0f'%(sum(est)/len(est)))
print('tokens est (~0.35 char/tok): %.0f'%(sum(est)/len(est)*0.35))
```