```python
# MEGA-ANALYSIS from existing data (no forward pass): size each fixable failure bucket precisely
import json, collections, re, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
P='$WSP_ROOT/wsp/practice/practice.jsonl'
rows=[json.loads(l) for l in open(P)]
byid={r['id']:r for r in rows}
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]

# ---- 0) what do fwd_2/fwd_5 contain, and where is my text-builder code?
import os
for d in ['fwd_2','fwd_5']:
    m=json.load(open(f'{W}/{d}/meta.json'))
    print(d,'meta:',{k:(str(v)[:100]) for k,v in m.items()})
hits=[k for k in range(1,172) if os.path.exists(f'{W}/.kq/code_{k}.py') and 'im_start' in open(f'{W}/.kq/code_{k}.py').read()]
print('builder code files:',hits[:8])

# ---- 1) wrong_answer subtypes on solved rows
def to_rat(v):
    try:
        s=str(v).strip().replace(' ','').replace(',','')
        if re.fullmatch(r'-?\d+',s): return Fraction(int(s))
        if re.fullmatch(r'-?\d+/\d+',s):
            n,dd=s.split('/'); return Fraction(int(n),int(dd))
        if re.fullmatch(r'-?\d*\.\d+',s): return Fraction(s)
        return None
    except Exception: return None
sub=collections.Counter(); byfam=collections.defaultdict(collections.Counter)
acc_int=[0,0]; acc_frac=[0,0]
for r in g1:
    if r['expected_status']!='solved': continue
    gold=json.loads(byid[r['id']]['gold_response']); gv=list(gold['answer'].values())[0]
    gint='/' not in str(gv)
    ok=r['correct'] in (True,'True')
    (acc_int if gint else acc_frac)[1]+=1; (acc_int if gint else acc_frac)[0]+=ok
    if ok or r['failure']!='wrong_answer': continue
    try: m=json.loads(r['response']); mv=list(m['answer'].values())[0]
    except Exception: sub['unparse']+=1; continue
    gr,mr=to_rat(gv),to_rat(mv)
    s=str(mv); form='int' if re.fullmatch(r'-?\d+',s) else ('frac' if re.fullmatch(r'-?\d+/\d+',s) else ('dec' if re.fullmatch(r'-?\d*\.\d+',s) else 'other'))
    if mr is None: k='fmt_other('+form+')'
    elif gint: k='intgold:' + ('decimalfmt' if form=='dec' else ('close' if abs(float(mr)-float(gr))<1e-6*max(1,abs(float(gr))) else 'wrongval'))
    else:
        if mr==gr: k='fracgold:exact'
        elif abs(float(mr)-float(gr))<1e-9*max(1,abs(float(gr))): k='fracgold:decimalfmt'
        elif abs(float(mr)-float(gr))<1e-2*max(1,abs(float(gr))): k='fracgold:rounded'
        else: k='fracgold:wrongval'
    sub[k]+=1; byfam[r['family']][k]+=1
    sub['form:'+form]+=1
    if str(gv) in str(m.get('explanation','')): sub['expl_has_goldstr']+=1
print('\nint-gold acc: %d/%d  frac-gold acc: %d/%d'%(acc_int[0],acc_int[1],acc_frac[0],acc_frac[1]))
print('wrong_answer subtypes:',sub.most_common())
print('by family:',{f:dict(c) for f,c in byfam.items()})

# ---- 2) needs-clarification rows: what exactly does the model write for missing facts
need=[r for r in g1 if r['expected_status']=='needs_clarification']
print('\nneeds rows:',len(need))
formc=collections.Counter()
for r in need:
    gold=json.loads(byid[r['id']]['gold_response'])
    try: m=json.loads(r['response']); mf=m.get('facts')
    except Exception: formc['unparse']+=1; continue
    if not isinstance(mf,dict): formc['facts_not_dict']+=1; continue
    for k,v in gold['facts'].items():
        if v is None:
            mv=mf.get(k,'ABSENT')
            formc[repr(mv)[:20]]+=1
print('missing-fact model values:',formc.most_common(10))
r0=[r for r in need if r['correct'] not in (True,'True')][0]
print('SAMPLE FAIL needs resp:',r0['response'][:330].replace('\n',' '))
rok=[r for r in need if r['correct'] in (True,'True')][0]
print('SAMPLE OK needs resp:',rok['response'][:330].replace('\n',' '))

# ---- 3) status confusions + unbounded examples
for es in ['infeasible','unbounded']:
    rs=[r for r in g1 if r['expected_status']==es]
    cm=collections.Counter()
    for r in rs:
        try: cm[json.loads(r['response']).get('status')]+=1
        except Exception: cm['unparse']+=1
    print(es,'n=',len(rs),'model status:',cm.most_common())

# ---- 4) wrong_facts on solved rows: what differs
wf=[r for r in g1 if r['expected_status']=='solved' and r['failure']=='wrong_facts']
c=collections.Counter(); ex=[]
for r in wf:
    gold=json.loads(byid[r['id']]['gold_response'])
    try: mf=json.loads(r['response']).get('facts')
    except Exception: c['unparse']+=1; continue
    if not isinstance(mf,dict) or set(mf)!=set(gold['facts']): c['keys']+=1; continue
    for k,v in gold['facts'].items():
        mv=mf.get(k)
        if str(v)==str(mv): continue
        try: same=Fraction(str(v))==Fraction(str(mv))
        except Exception: same=False
        c[('valfmt' if same else 'valdiff')]+1
        if not same and len(ex)<5: ex.append((k,v,mv,r['view']))
print('\nsolved wrong_facts n=',len(wf),dict(c),'examples:',ex)
```