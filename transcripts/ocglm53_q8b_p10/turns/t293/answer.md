```python
# same run with corrected practice path
import json, numpy as np, collections, torch
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
def PF(s):
    s=str(s).strip().strip('"')
    try:
        if '/' in s: a,b=s.split('/'); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception: return None
rows=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
fix=collections.Counter(); det=collections.defaultdict(list)
for r in rows:
    gold=json.loads(prac[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: fix['unparse']+=1; continue
    st=gold['status']; ms=m.get('status'); mf=m.get('facts'); ma=m.get('answer')
    if r['correct']: fix[(st,'CORRECT')]+=1; continue
    facts_ok = isinstance(mf,dict) and set(mf)==set(gold['facts']) and all((str(mf[k]).strip()==str(v).strip() or (PF(mf[k]) is not None and PF(mf[k])==PF(v))) for k,v in gold['facts'].items())
    ans_ok = (ma=={} if st!='solved' else (isinstance(ma,dict) and set(ma)==set(gold['answer']) and all(PF(ma.get(k))==PF(v) for k,v in gold['answer'].items())))
    if st=='needs_clarification':
        nullbad = isinstance(mf,dict) and any(v is None and str(mf.get(k)).strip().strip('"') in ('?','') for k,v in gold['facts'].items())
        if ms=='needs_clarification' and nullbad and ans_ok: fix['nc: FIX_null']+=1; det['nc_null'].append(r['id'])
        elif ms=='needs_clarification': fix['nc: status_ok_other']+=1
        else: fix['nc: status_wrong']+=1
    elif st=='infeasible':
        if ms=='unbounded' and facts_ok and ans_ok: fix['inf: FIX_un2in']+=1; det['inf_un'].append(r['id'])
        elif ms=='infeasible': fix['inf: ok_other']+=1
        else: fix['inf: wrong']+=1
    elif st=='unbounded':
        if ms=='solved': fix['unb: solved']+=1
        elif ms=='unbounded': fix['unb: ok_other']+=1
        else: fix['unb: wrong']+=1
    else:
        if isinstance(ma,dict) and set(ma)==set(gold['answer']) and all(PF(ma.get(k))==PF(v) for k,v in gold['answer'].items()): fix['sol: value_ok_fmt']+=1
        else: fix['sol: value_wrong']+=1
for k,v in fix.most_common(): print('  ',v,k)
# design numbers
SLASH,DOT,NUL,NE,SO,Q=14,13,9448,33473,9240,674
lnw=load_original('model.norm.weight').numpy().astype(np.float64)
lmw=load_original('lm_head.weight').numpy().astype(np.float64)
gwt={t:lnw*lmw[t] for t in [SLASH,DOT,NUL,NE,SO,Q]}
for t,nm in [(SLASH,'/'),(DOT,'.'),(NUL,' null'),(Q,'"'),(NE,'ne'),(SO,'so')]: print(nm,t,'||gw||=%.3f'%np.linalg.norm(gwt[t]))
for a,b,nm in [(SLASH,DOT,'/-.'),(SLASH,Q,'/-"'),(NUL,Q,'null-"'),(NE,SO,'ne-so'),(SLASH,NUL,'/-null')]:
    print('cos',nm,'%.3f'%(gwt[a]@gwt[b]/np.linalg.norm(gwt[a])/np.linalg.norm(gwt[b])))
H5a=H5 if isinstance(H5,np.ndarray) else np.asarray(H5)
rms=np.sqrt((H5a.astype(np.float64)**2).mean(1))
for tg in ['numpos','factmiss','factpres','statusval']: print('rms h35 %s med %.2f'%(tg,np.median(rms[bytag[tg]])))
for j in [10596,5840,10002]: print('neuron',j, {tg: round(float(np.median(A35[ii,j])),1) for tg,ii in bytag.items() if len(ii)})
pi=json.load(open(W+'/probe_items.json'))
fam=collections.defaultdict(list)
for i in bytag['numpos']: fam[prac[pi[i]['id']]['family']].append(float(A35[i,10596]))
print('10596 by fam:', {k:'%.1f/%.1f/%.1f'%(min(v),np.median(v),max(v)) for k,v in fam.items()})
for r in rows:
    g=json.loads(prac[r['id']]['gold_response'])
    if g['status']!='solved' and r['correct']: print('CORRECT non-solved:', r['id'], r['response'][:160])
```