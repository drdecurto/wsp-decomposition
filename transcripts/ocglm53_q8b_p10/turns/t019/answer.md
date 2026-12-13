Key finding: the grader accepts exact decimals but the model writes *rounded* decimals for non-terminating rationals (it even does digit-by-digit long division: "8502.555555555556"). Let me check whether wrong values are wrong-formula vs wrong-arithmetic, and categorize facts failures.```python
# Are wrong values wrong-formula (matches alternative formula) or arithmetic slips? Facts failure taxonomy.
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
def F(x):
    try: return Fraction(str(x).strip())
    except: return None
# formula check per family
alt=collections.Counter()
for g in G:
    if g['correct'] or not g['response']: continue
    m=pm(g['response'])
    if not m or g['expected_status']!='solved': continue
    pr=byid[g['id']]; w=pr['world']['facts']; gold=json.loads(pr['gold_response']); ga=gold['answer']; ma=m.get('answer') or {}
    if set(ma)!=set(ga): continue
    f=pr['family']; mv=F(list(ma.values())[0]) if ma else None; gv=F(list(ga.values())[0])
    if mv is None or gv is None: continue
    cands={}
    if f=='mean':
        a,b,wa,wb=(F(w.get(k)) for k in ['a','b','weight_a','weight_b'])
        if None not in (a,b,wa,wb):
            cands['weighted']=(a*wa+b*wb)/(wa+wb); cands['plain']=(a+b)/2; cands['sum']=a*wa+b*wb; cands['wsum']=wa+wb
    if f=='variance':
        a,b,c=(F(w.get(k)) for k in ['a','b','c'])
        if None not in (a,b,c):
            n=3; mu=(a+b+c)/n
            var_p=sum((x-mu)**2 for x in (a,b,c))/n
            var_s=sum((x-mu)**2 for x in (a,b,c))/(n-1)
            cands['popu']=var_p; cands['sample']=var_s; cands['meanabs']=sum(abs(x-mu) for x in (a,b,c))/n; cands['mu']=mu
    if f=='energy':
        cap,ef,wt=(F(w.get(k)) for k in ['capacity_wh','efficiency','watts'])
        if None not in (cap,ef,wt):
            cands['cap*ef/w']=cap*ef/wt; cands['cap/w']=cap/wt; cands['cap*ef']=cap*ef; cands['cap']=cap
    if f=='rate':
        d,t=(F(w.get(k)) for k in ['distance_km','duration_h'])
        if None not in (d,t): cands['d/t']=d/t; cands['t/d']=t/d; cands['d*t']=d*t
    if f=='product':
        tot=F(w.get('total'))
        if tot is not None:
            cands['max']=4*tot**3/27; cands['x=y=tot/2']=(tot/2)**2*(tot/2); cands['tot']=tot; cands['tot^2']=tot*tot; cands['tot^3']=tot**3
    hit=[k for k,v in cands.items() if v==mv]
    alt[(f,tuple(hit) if hit else 'no_match')]+=1
print('FORMULA MATCH (family, matching candidate formula for model value):')
for k,v in sorted(alt.items()): print('  ',k,v)
# facts failure taxonomy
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
        elif re.fullmatch(r'-?\d+',str(mv)) is None and re.fullmatch(r'-?\d+',str(gv) or ''): tax[(pr['family'],'value_not_bare_number')]+=1
        else: tax[(pr['family'],'value_diff')]+=1
print('FACTS TAXONOMY:')
for k,v in sorted(tax.items()): print('  ',k,v)
```