Clear picture emerging: the model often *knows* the value but writes a rounded decimal instead of the exact fraction. Let me check whether the exact fraction appears in its explanation, and what correct rows look like.```python
# Do explanations contain the exact fraction? What do correct rows write? How far off are wrong values?
import json, collections, re
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def val(x):
    try:
        s=str(x).strip()
        if re.fullmatch(r'-?\d+(\.\d+)?',s) or re.fullmatch(r'-?\d+/-?\d+',s): return Fraction(s)
    except: pass
    return None
# 1) correct rows answer format
cf=collections.Counter()
for g in G:
    if g['correct']:
        m=pm(g['response']); a=m['answer']
        for k,v in a.items():
            s=str(v); cf['frac' if '/' in s else ('int' if re.fullmatch(r'\d+',s) else 'dec')]+=1
print('CORRECT row answer value formats:',dict(cf))
# 2) FMT/NEAR rows: does explanation contain exact fraction?
n_expl_frac=0; n_fmt=0; samples=[]
for g in G:
    if g['correct'] or not g['response']: continue
    m=pm(g['response']); pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if gold['status']!='solved': continue
    ma=m.get('answer') or {}; ga=gold.get('answer') or {}
    if set(ma)!=set(ga) or not ga: continue
    ok=all(val(ma[k]) is not None and abs(float(val(ma[k]))-float(val(ga[k])))<=0.03*max(1.0,abs(float(val(ga[k])))) for k in ga)
    if not ok: continue
    n_fmt+=1
    expl=(m.get('explanation') or '')
    has=any(str(v) in expl for v in ga.values())
    n_expl_frac+=has
    if len(samples)<6: samples.append((pr['family'],str(ma),str(ga),expl[:130]))
print('rows with right value(3%%): %d; explanation contains gold string: %d'%(n_fmt,n_expl_frac))
for s in samples: print('S',s[0],'| M:',s[1][:60],'| G:',s[2][:40],'| E:',s[3])
# 3) truly wrong: relative error distribution
errs=[]
for g in G:
    if g['correct']: continue
    m=pm(g['response']); pr=byid[g['id']]; gold=json.loads(pr['gold_response'])
    if gold['status']!='solved' or not m: continue
    ma=m.get('answer') or {}; ga=gold.get('answer') or {}
    if set(ma)!=set(ga): continue
    for k in ga:
        a=val(ma.get(k)); b=val(ga[k])
        if a is not None and b is not None and float(b)!=0:
            errs.append((pr['family'],abs(float(a)-float(b))/abs(float(b))))
import statistics
print('n value pairs compared:',len(errs))
for f in ['affine','energy','mean','product','rate','variance']:
    e=[x[1] for x in errs if x[0]==f]
    if e: print(' RELERR %s n=%d median=%.4f frac_within_1e-6=%.2f'%(f,len(e),statistics.median(e),sum(1 for x in e if x<1e-6)/len(e)))
```