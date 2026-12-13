```python
# Build a grader that exactly matches the evaluation semantics, validate on gen_1, then grade gen_3 by prompt variant
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r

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
    if isinstance(gv,str):
        g=to_frac(gv)
        if g is None: return isinstance(mv,str) and mv==gv
        return to_frac(mv)==g
    if isinstance(gv,(int,float)):
        return to_frac(mv)==to_frac(gv)
    return False

def dict_eq(mv,gd):
    if not isinstance(mv,dict) or set(mv)!=set(gd): return False
    return all(val_eq(mv[k],gd[k]) for k in gd)

def grade(resp, gold_resp_text):
    gold=json.loads(gold_resp_text)
    t=resp.strip()
    if t.startswith((chr(96)*3+'json',chr(96)*3)): t=t.split(chr(96)*3)[1] if False else re.sub('^'+chr(96)*3+'(json)?|'+chr(96)*3+'$','',t,flags=re.M).strip()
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
    else:
        if not (isinstance(m['answer'],dict) and len(m['answer'])==0): return (False,'wrong_answer')
    return (True,None)

def validate(rows,name):
    agree=0; dis=[]
    f_mine=collections.Counter(); f_file=collections.Counter()
    for r in rows:
        ok,why=grade(r['response'], prac[r['id']]['gold_response'])
        f_mine[why]+=1; f_file[r['failure'] if r['failure'] not in (None,'None') else 'ok']+=1
        if ok==(r['correct'] in (True,'True')): agree+=1
        else: dis.append((r['id'][:8],why,r['failure'],r['correct']))
    print(f'== {name}: n={len(rows)} agree={agree}/{len(rows)}')
    print(' mine:',dict(f_mine)); print(' file:',dict(f_file))
    for d in dis[:8]: print('  DIS',d)
    return dis

g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
dis=validate(g1,'gen_1')
g3=[json.loads(l) for l in open(W+'/gen_3.jsonl')]
pv=json.load(open(W+'/pv_meta.json'))
assert len(pv)==len(g3)
# attach variant
for r,m in zip(g3,pv): r['v']=m['v']; r['gstatus']=m['status']
byv=collections.defaultdict(lambda:[0,0])
byvf=collections.defaultdict(lambda:[0,0])
fmt=collections.defaultdict(collections.Counter)
for r in g3:
    ok,why=grade(r['response'], prac[r['id']]['gold_response'])
    byv[r['v']][0]+=ok; byv[r['v']][1]+=1
    byvf[(r['v'],r['family'])][0]+=ok; byvf[(r['v'],r['family'])][1]+=1
    if ok or why in('wrong_answer',):
        m=None
        try:
            t=r['response']; m=json.loads(t[t.find('{'):t.rfind('}')+1])
        except: pass
        if m and r['gstatus']=='solved' and isinstance(m.get('answer'),dict):
            s=''.join(str(v) for v in m['answer'].values())
            k='slash' if '/' in s else ('dot' if '.' in s else 'int')
            fmt[r['v']][k]+=1
print('\n== gen_3 accuracy by variant ==')
for v in sorted(byv): print(f'  {v}: {byv[v][0]}/{byv[v][1]} = {byv[v][0]/byv[v][1]:.3f}')
print('== by variant x family ==')
fams=sorted(set(f for _,f in byvf))
print('        '+' '.join(f'{f[:8]:>10}' for f in fams))
for v in sorted(set(v for v,_ in byvf)):
    print(f'  {v}: '+' '.join(f'{byvf[(v,f)][0]:>4}/{byvf[(v,f)][1]:<5}' for f in fams))
print('== answer format by variant (solved-expected, incl wrong) ==')
for v in sorted(fmt): print(' ',v,dict(fmt[v]))
# status/facts-only gains: failure breakdown by variant
fb=collections.defaultdict(collections.Counter)
for r in g3:
    ok,why=grade(r['response'], prac[r['id']]['gold_response'])
    fb[r['v']][why]+=1
for v in sorted(fb): print(' fails',v,dict(fb[v]))
```