```python
# (fixed sort) formula match + facts taxonomy
import json, collections, re
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$GROUP/group' if False else '$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
alt=collections.Counter()
for g in G:
    if g['correct'] or not g['response']: continue
    m=pm(g['response'])
    if not m or g['expected_status']!='solved': continue
    pr=byid[g['id']]; w=pr['world']['facts']; gold=json.loads(pr['gold_response']); ga=gold['answer']; ma=m.get('answer') or {}
    if set(ma)!=set(ga) or not ga: continue
    f=pr['family']; mv=F(list(ma.values())[0]); gv=F(list(ga.values())[0])
    if mv is None or gv is None: continue
    cands={}
    if f=='mean':
        try:
            a,b,wa,wb=(F(w[k]) for k in ['a','b','weight_a','weight_b']); cands['weighted']=(a*wa+b*wb)/(wa+wb); cands['plain']=(a+b)/2; cands['sum']=a*wa+b*wb
        except: pass
    if f=='variance':
        try:
            a,b,c=(F(w[k]) for k in ['a','b','c']); mu=(a+b+c)/3
            cands['popu']=sum((x-mu)**2 for x in (a,b,c))/3; cands['sample']=sum((x-mu)**2 for x in (a,b,c))/2; cands['mu']=mu
        except: pass
    if f=='energy':
        try:
            cap,ef,wt=(F(w[k]) for k in ['capacity_wh','efficiency','watts']); cands['cap*ef/w']=cap*ef/wt; cands['cap/w']=cap/wt; cands['cap*ef']=cap*ef
        except: pass
    if f=='wrong fam' or False: pass
    if f=='rate':
        try:
            d,t=(F(w[k]) for k in ['distance_km','duration_h']); cands['d/t']=d/t; cands['t/d']=t/d
        except: pass
    if f=='product':
        try:
            tot=F(w['total']); cands['max(4t^3/27)']=4*tot**3/27; cands['(t/2)^3']=(tot/2)**3; cands['t^3']=tot**3; cands['t^2']=tot*tot
        except: pass
    if f=='affine':
        try:
            a,b=F(w['a']),F(w['b']); cands['b/a']=b/a if a!=0 else None; cands['b*a']=b*a; cands['b']=b
        except: pass
    hit=tuple(k for k,v in cands.items() if v is not None and v==mv)
    alt[(f,hit if hit else 'NO_MATCH')]+=1
for k in sorted(alt,key=str): print('FORMULA',k,alt[k])
tax=collections.Counter()
for g in G:
    if 'wrong_facts' not in (g['failure'] or '').split('+'): continue
    m=pm(g['response']); pr=byid[g['id']]; gf=json.loads(pr['gold_response'])['facts']; mf=(m or {}).get('facts')
    if not isinstance(mf,dict): tax['no_facts_obj']+=1; continue
    for k in set(mf)|set(gf):
        mv=mf.get(k); gv=gf.get(k)
        if mv==gv: continue
        if k not in mf: tax[(pr['family'],'missing_key')]+=1
        elif k not in gf: tax[(pr['family'],'extra_key')]+=1
        elif gv is not None and re.fullmatch(r'-?\d+',str(gv)) and str(mv)!=str(gv): tax[(pr['family'],'numeric_other')]+=1
        else: tax[(pr['family'],'value_diff')]+=1
for k in sorted(tax,key=str): print('FACTS',k,tax[k])
```