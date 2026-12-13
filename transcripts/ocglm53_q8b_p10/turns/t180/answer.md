```python
# ANALYSIS (no forward passes): (1) gen_1 solved-row failure anatomy: format vs arithmetic vs copy-opportunity; (2) gen_3 A-D on solved rows; (3) fwd_5 value-start topk; (4) fwd_2 intpart/gold topk
import json, collections, re
import numpy as np
from fractions import Fraction
import sympy

W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}

def to_rat(v):
    try:
        if isinstance(v,bool): return None
        if isinstance(v,int): return Fraction(v)
        if isinstance(v,float): return Fraction(str(v)) if v==v else None
        s=str(v).strip().replace(' ','').replace(',','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,d=s.split('/'); return Fraction(int(n),int(d))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        r=sympy.sympify(s, rational=True)
        if r.is_Rational: return Fraction(int(r.p),int(r.q))
        return None
    except Exception: return None

# ---------- PART 1: gen_1 solved rows ----------
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
sol=[r for r in g1 if r['expected_status']=='solved']
print('== gen_1 solved-expected:',len(sol),'correct:',sum(r['correct'] in (True,'True') for r in sol))
print('failures:',collections.Counter(r['failure'] for r in sol).most_common())
fmt=collections.Counter(); copy_opp=0; nwa=0; byfam=collections.defaultdict(collections.Counter)
for r in sol:
    if r['failure']!='wrong_answer': continue
    nwa+=1
    gold=json.loads(byid[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: fmt['unparseable']+=1; byfam[r['family']]['unparseable']+=1; continue
    ga=list(gold['answer'].values()); ma=m.get('answer')
    if not isinstance(ma,dict) or not ma: fmt['ans_not_dict']+=1; byfam[r['family']]['ans_not_dict']+=1; continue
    ma=list(ma.values())
    gvs=[to_rat(x) for x in ga]; mvs=[to_rat(x) for x in ma]
    if any(v is None for v in gvs) or any(v is None for v in mvs): fmt['parse_fail']+=1; byfam[r['family']]['parse_fail']+=1; continue
    if gvs==mvs: fmt['equal?']+=1; continue
    rel=[abs(float(a)-float(b))/max(1e-12,abs(float(a))) for a,b in zip(gvs,mvs)]
    mx=max(rel)
    if mx<1e-9: k='format_only'
    elif mx<0.02: k='close_2pct'
    else: k='wrong_value'
    fmt[k]+=1; byfam[r['family']][k]+=1
    ex=str(m.get('explanation',''))
    found=False
    for mm in re.finditer(r'(\d+)\s*/\s*(\d+)',ex):
        if to_rat(mm.group(1)+'/'+mm.group(2))==gvs[0]: found=True; break
    if gvs[0]==to_rat(re.sub(r'[^\d./-]','',ex)[:0] or 'x'): pass
    if found: copy_opp+=1
print('wrong_answer n=',nwa,'subtypes:',fmt.most_common())
print('copy-opportunity (some p/q in explanation == gold):',copy_opp)
print('by family:',{k:dict(v) for k,v in byfam.items()})

# quick: wrong_facts and wrong_status anatomy
for fcat in ['wrong_facts','wrong_status']:
    sub=[r for r in g1 if r['failure']==fcat][:6]
    print(f'-- {fcat} samples:')
    for r in sub[:4]:
        gold=json.loads(byid[r['id']]['gold_response'])
        try: m=json.loads(r['response'])
        except Exception: m={}
        print('   gold status',gold['status'],'facts',gold['facts'],'| model status',m.get('status'),'facts',m.get('facts'),'| exp',byid[r['id']]['expected_status'])

# ---------- PART 2: gen_3 variants on solved rows ----------
pv=json.load(open(W+'/pv_meta.json')); g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
occ=collections.defaultdict(int); key2v={}
for x in pv:
    k=(x['id'],occ[x['id']]); key2v[k]=x['v']; occ[x['id']]+=1
print('== pv view mix:',collections.Counter((x['view'],x['status']=='solved') for x in pv).most_common(8))
occ2=collections.defaultdict(int); dv=collections.defaultdict(lambda:[0,0]); df=collections.defaultdict(collections.Counter)
for r in g3:
    k=(r['id'],occ2[r['id']]); occ2[r['id']]+=1; v=key2v[k]
    issub = byid[r['id']]['gold_response'] and json.loads(byid[r['id']]['gold_response'])['status']=='solved'
    if not issub: continue
    dv[v][1]+=1
    if r['correct'] in (True,'True'): dv[v][0]+=1
    else: df[v][r['failure']]+=1
print('gen_3 SOLVED-only per variant:',{k:f'{v[0]}/{v[1]}={v[0]/max(1,v[1]):.2f}' for k,v in sorted(dv.items())})
for v in sorted(df): print('  ',v,df[v].most_common())
# one variant D response
for r,x in zip(g3,pv):
    if key2v.get((r['id'],0))=='D' and r['correct'] in (True,'True'):
        print('== sample D-correct response:',r['response'][:400]); break
```