```python
# ANALYZE pass 4 (pv2b: A/E/H/F2 on 114 problems x4) — isolate order-vs-compute mechanisms
import json, collections, re, numpy as np
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
meta=json.load(open(W+'/pv2b_meta.json'))
g4=[json.loads(l) for l in open(W+'/gen_4.jsonl')]
assert len(meta)==len(g4)==456
for r,m in zip(g4,meta): r['v']=m['v']; r['gstatus']=m['status']; r['fam']=m['family']
def to_frac(v):
    if isinstance(v,bool): return None
    if isinstance(v,int): return Fraction(v)
    if isinstance(v,float): return Fraction(str(v))
    if isinstance(v,str):
        try: return Fraction(v.strip())
        except: return None
    return None
def val_eq(mv,gv):
    if gv is None: return mv is None
    g=to_frac(gv)
    if g is None: return isinstance(mv,str) and mv==gv
    return to_frac(mv)==g
def dict_eq(mv,gd):
    if not isinstance(mv,dict) or set(mv)!=set(gd): return False
    return all(val_eq(mv[k],gd[k]) for k in gd)
def grade(resp,goldtxt):
    gold=json.loads(goldtxt); t=resp.strip()
    i,j=t.find('{'),t.rfind('}')
    if i<0 or j<=i: return (False,'invalid_json')
    if t[:i].strip() or t[j+1:].strip(): return (False,'invalid_json')
    try: m=json.loads(t[i:j+1])
    except: return (False,'invalid_json')
    if not isinstance(m,dict) or set(m)!={'status','answer','facts','explanation'}: return (False,'wrong_schema')
    if m['status']!=gold['status']: return (False,'wrong_status')
    if not dict_eq(m['facts'],gold['facts']): return (False,'wrong_facts')
    if gold['status']=='solved':
        if not dict_eq(m['answer'],gold['answer']): return (False,'wrong_answer')
    elif not (isinstance(m['answer'],dict) and len(m['answer'])==0): return (False,'wrong_answer')
    return (True,None)
# per variant accuracy + failure taxonomy + key orders + compute-before-answer
keyre=re.compile(r'"(status|answer|facts|explanation)"\s*:')
acc=collections.defaultdict(lambda:[0,0]); fail=collections.defaultdict(collections.Counter)
fmt=collections.defaultdict(collections.Counter); ko=collections.defaultdict(collections.Counter)
valright=collections.defaultdict(lambda:[0,0]); ansval_in_expl=collections.defaultdict(lambda:[0,0])
expltok=collections.defaultdict(list); tokn=collections.defaultdict(list)
for r in g4:
    ok,why=grade(r['response'],prac[r['id']]['gold_response'])
    v=r['v']; acc[v][0]+=ok; acc[v][1]+=1; fail[v][why]+=1
    ko[v][tuple(x.group(1) for x in keyre.finditer(r['response']))[:4]]+=1
    tokn[v].append(r['completion_tokens'])
    m=None
    try: m=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
    except: pass
    if m and isinstance(m.get('answer'),dict) and r['gstatus']=='solved':
        s=''.join(str(x) for x in m['answer'].values())
        fmt[v]['slash' if '/' in s else ('dot' if '.' in s else 'int')]+=1
        av=[str(x) for x in m['answer'].values()]
        e=str(m.get('explanation',''))
        # is the answer VALUE correct (regardless of format)?
        gd=prac[r['id']]['gold_response']; g=json.loads(gd)
        vr=dict_eq(m['answer'],g['answer'])
        valright[v][0]+=vr; valright[v][1]+=1
        if av and all(x in e for x in av): ansval_in_expl[v][0]+=1
        ansval_in_expl[v][1]+=1
    if m and isinstance(m.get('explanation'),str): expltok[v].append(len(m['explanation']))
print('== accuracy by variant ==')
for v in sorted(acc): print(f'  {v}: {acc[v][0]}/{acc[v][1]} = {acc[v][0]/acc[v][1]:.3f}')
print('== answer format (solved-exp) ==')
for v in sorted(fmt): print('  ',v,dict(fmt[v]))
print('== answer value CORRECT (format ignored) ==')
for v in sorted(valright): print(f'  {v}: {valright[v][0]}/{valright[v][1]} = {valright[v][0]/valright[v][1]:.3f}')
print('== answer value appears in explanation (solved-exp) ==')
for v in sorted(ansval_in_expl): print(f'  {v}: {ansval_in_expl[v][0]}/{ansval_in_expl[v][1]}')
print('== key orders ==')
for v in sorted(ko):
    for k,c in ko[v].most_common(4): print(f'  {v}: {k} x{c}')
print('== failures by variant ==')
for v in sorted(fail): print('  ',v,dict(fail[v]))
print('== mean tokens / expl chars ==')
for v in sorted(tokn): print(f'  {v}: tok {np.mean(tokn[v]):.0f} | expl chars {np.mean(expltok[v]) if expltok[v] else 0:.0f}')
# within-problem variant comparison (paired): A vs E, A vs F2 (solved-status problems)
pair=collections.defaultdict(lambda:[0,0])
byid=collections.defaultdict(dict)
for r in g4:
    ok,_=grade(r['response'],prac[r['id']]['gold_response']); byid[r['id']][r['v']]=ok
for pid,d in byid.items():
    for a,b in [('A','E'),('A','H'),('A','F2'),('E','F2'),('H','F2')]:
        if a in d and b in d:
            pair[(a,b)][0]+= (d[b] and not d[a]); pair[(a,b)][1]+= (d[a] and not d[b])
print('== paired flips (b wins / a wins) ==')
for k in sorted(pair): print('  ',k,pair[k])
# value-correct flips
valbyid=collections.defaultdict(dict)
for r in g4:
    m=None
    try: m=json.loads(r['response'][r['response'].find('{'):r['response'].rfind('}')+1])
    except: pass
    g=json.loads(prac[r['id']]['gold_response'])
    if r['gstatus']=='solved' and m and isinstance(m.get('answer'),dict):
        valbyid[r['id']][r['v']]=dict_eq(m['answer'],g['answer'])
pv=collections.defaultdict(lambda:[0,0])
for pid,d in valbyid.items():
    for a,b in [('A','E'),('A','H'),('A','F2'),('E','F2'),('H','F2')]:
        if a in d and b in d:
            pv[(a,b)][0]+= (d[b] and not d[a]); pv[(a,b)][1]+= (d[a] and not d[b])
print('== paired VALUE-correct flips ==')
for k in sorted(pv): print('  ',k,pv[k])
```