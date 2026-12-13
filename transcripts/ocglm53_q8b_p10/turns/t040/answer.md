Now I have the previous session's full plan. The story emerging: accuracy 81/512 (15.8%), and by family affine 41/68, rate 21/70, but **mean/product/variance/energy all 0%**. Combined with `has_dot` 233/308 and gold answers being mostly fractions (365/408 non-integer), my leading hypothesis: **the model does the arithmetic but writes decimal approximations, failing every fractional-gold row on format**. Let me quantify this precisely (free analysis, no pass):

```python
# STEP A1: quantify the format-failure story from gen_1 + practice data
import json, collections, random
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
held=set(json.load(open(W+'/heldout_groups.json')))
p1=json.load(open(W+'/pass1_ids.json')); p1ids=set(p1 if isinstance(p1,list) else p1.keys())
gid={g['id']:g for g in G}
print('pass1 ids:',len(p1ids),'| pass1 rows from HELDOUT groups:',sum(1 for i in p1ids if byid[i]['group_id'] in held))
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
recs=[]
for g in G:
    if g['expected_status']!='solved': continue
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); ga=gold['answer']
    if not ga: continue
    k=sorted(ga)[0]; gs=str(ga[k]); gv=F(gs)
    m=pm(g['response']); ms=mv=None
    if m and isinstance(m.get('answer'),dict) and k in m['answer']:
        ms=str(m['answer'][k]); mv=F(ms)
    recs.append(dict(fam=g['family'],lang=g['language'],view=g['view'],correct=g['correct'],
                     gint=(gv is not None and gv.denominator==1),gv=gv,gs=gs,mv=mv,ms=ms))
fam=collections.defaultdict(collections.Counter)
for r in recs:
    c=fam[r['fam']]; c['n']+=1; c['int' if r['gint'] else 'frac']+=1
    if r['correct']:
        c['ok']+=1; c['ok_int' if r['gint'] else 'ok_frac']+=1
        if r['ms'] and '/' in r['ms']: c['ok_frac_modelslash']+=1
    elif not r['gint']:
        if r['mv'] is None: c['f_unpar']+=1
        elif r['mv']==r['gv']: c['f_exactStrdiff']+=1
        elif float(r['mv'])==float(r['gv']): c['f_floatEXACT']+=1
        elif abs(float(r['mv'])-float(r['gv']))<=0.03*max(1,abs(float(r['gv']))): c['f_near3']+=1
        else: c['f_far']+=1
        if r['ms'] and '/' in r['ms']: c['f_modelslash']+=1
    else: c['int_wrong']+=1
for f in sorted(fam): print(f, dict(fam[f]))
tol=collections.Counter(); dend=collections.Counter()
for r in recs:
    if r['gint'] and r['correct']:
        tol['intOK_dot' if (r['ms'] and '.' in r['ms']) else 'intOK_plain']+=1
        if r['ms'] and '/' in r['ms']: tol['intOK_slash']+=1
    if not r['gint']: dend[str(r['gv'].denominator)]+=1
print('GRADER-TOL correct int-gold forms:',dict(tol))
print('GOLD denominators (frac rows):',dend.most_common(12))
byl=collections.defaultdict(lambda:[0,0,0,0])
for r in recs:
    l=byl[r['lang']]; l[2]+=1; l[3]+=r['correct']
    if not r['gint']: l[0]+=1; l[1]+=r['correct']
print('LANG fracok/frac allok/all:',{k:'%d/%d %d/%d'%tuple(v) for k,v in sorted(byl.items())})
gf=collections.Counter(); random.seed(0)
for r0 in rows:
    g=json.loads(r0['gold_response'])
    if r0['view']=='boundary' or not g.get('answer'): continue
    for v in g['answer'].values():
        s=str(v); gf['slash' if '/' in s else ('dot' if '.' in s else ('int' if s.lstrip('-').isdigit() else 'other'))]+=1
ff=collections.Counter()
for r0 in random.sample(rows,3000):
    g=json.loads(r0['gold_response'])
    for v in (g.get('facts') or {}).values():
        s=str(v); ff['slash' if '/' in s else ('dot' if '.' in s else ('num' if s.lstrip('-').isdigit() else 'str'))]+=1
print('PRACTICE gold answer forms:',dict(gf),'| facts forms:',dict(ff))
```