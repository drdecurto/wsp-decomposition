```python
# Quantify fixable sets precisely + margins at decision points from fwd_6 + gating neuron candidates from fwd_5
import json, os, re, collections, numpy as np
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
# ---- 1) fixable sets on gen_1 (A-variant rows of gen_3/4 too) ----
def PF(s):
    s=str(s).strip().strip('"')
    try:
        if '/' in s: a,b=s.split('/'); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception: return None
from fractions import Fraction
rows=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
fix=collections.Counter(); detail=collections.defaultdict(list)
for r in rows:
    gold=json.loads(prac[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: fix['unparse']+=1; continue
    st=gold['status']; ms=m.get('status'); mf=m.get('facts'); ma=m.get('answer')
    if r['correct']: fix[(st,'CORRECT')]+=1; continue
    facts_ok = isinstance(mf,dict) and set(mf)==set(gold['facts']) and all(
        (PF(mf[k])=PF(v) if False else (str(mf[k]).strip()==str(v).strip() or (PF(mf[k]) is not None and PF(mf[k])==PF(v)))) for k,v in gold['facts'].items())
    ans_ok = (ma=={} if st!='solved' else (isinstance(ma,dict) and set(ma)==set(gold['answer']) and all(PF(ma.get(k))==PF(v) for k,v in gold['answer'].items())))
    if st=='needs_clarification':
        nullbad = isinstance(mf,dict) and any(v is None and str(mf.get(k)).strip() in ('?','"?','') for k,v in gold['facts'].items())
        if ms=='needs_clarification' and nullbad and ans_ok:
            fix['nc: FIXABLE_null']+=1; detail['nc_null'].append(r['id'])
        elif ms=='needs_clarification': fix['nc: status_ok_other_wrong']+=1
        else: fix['nc: status_wrong']+=1
    elif st=='infeasible':
        if ms=='unbounded' and facts_ok and ans_ok: fix['inf: FIXABLE_un->in']+=1; detail['inf_un'].append(r['id'])
        elif ms=='infeasible': fix['inf: status_ok_other']+=1
        else: fix['inf: status_wrong_'+str(ms)[:10]]+=1
    elif st=='unbounded':
        if ms=='solved': fix['unb: solved (hard)']+=1
        elif ms=='unbounded': fix['unb: status_ok_other']+=1
        else: fix['unb: status_wrong']+=1
    else:
        if isinstance(ma,dict) and set(ma)==set(gold['answer']) and all(PF(ma.get(k))==PF(v) for k,v in gold['answer'].items()):
            fix['solved: value_ok_fmt (hard)']+=1
        else: fix['solved: value_wrong (hard)']+=1
print('gen_1 fixable sets:')
for k,v in fix.most_common(): print('  ',v,k)
```