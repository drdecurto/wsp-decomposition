```python
# Diagnose wrong_answer: are model answers numerically close (decimal approximations) vs gold rationals? by language
from fractions import Fraction
E=rd('gen_5_edited.jsonl')
Pd={}
import itertools
# load gold for these ids
need=set(ids)
for f in glob.glob(PRACTICE+'/*.jsonl'):
    for l in open(f):
        d=json.loads(l)
        if d['id'] in need: Pd[d['id']]=d
print(len(Pd))
def fr(x):
    try: return Fraction(str(x).replace(',','.'))
    except: return None
cat=collections.Counter(); ex=collections.defaultdict(list)
for r in E:
    if r['failure']!='wrong_answer': continue
    g=json.loads(Pd[r['id']]['gold_response'])['answer']
    try: m=json.loads(r['response'])['answer']
    except: cat['parse']+=1; continue
    for k,gv in g.items():
        mv=m.get(k); gf=fr(gv); mf=fr(mv)
        if mf is None: c='nonnum'
        elif mf==gf: c='eq'
        elif gf and abs(float(mf-gf))<=1e-3*max(1,abs(float(gf))): c='close'
        else: c='far'
        cat[c]+=1; ex[(c,r['language'])].append((gv,mv))
print(cat)
for key in [('close','de'),('far','de'),('nonnum','pt'),('far','pt'),('far','es')]: print(key, ex[key][:4])
```