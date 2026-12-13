```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r

def parse_num(v):
    if isinstance(v,(int,float)):
        return float(v)
    if isinstance(v,str):
        s=v.strip().replace(',','')
        try:
            if '/' in s:
                a,b=s.split('/',1); return float(a)/float(b)
            return float(s)
        except Exception: return None
    return None

cats={'exact_float_match':0,'round_int':0,'rel_err_1e3':0,'rel_err_1e2':0,'way_off':0,'unparseable':0}
examples={k:[] for k in cats}
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=gold[r['id']]; gr=json.loads(g['gold_response'])
    try: resp=json.loads(r['response'])
    except: cats['unparseable']+=1; continue
    ga=gr.get('answer',{}); ma=resp.get('answer',{})
    if set(ga)!=set(ma): cats['unparseable']+=1; continue
    worst=0.0
    for k in ga:
        gf=parse_num(ga[k]); mf=parse_num(ma[k])
        if gf is None or mf is None: worst=None; break
        if abs(gf)<1e-12: err=abs(mf-gf)
        else: err=abs(mf-gf)/abs(gf)
        worst=max(worst if worst else 0.0, err)
    if worst is None: cats['unparseable']+=1; examples['unparseable'].append(r); continue
    if worst==0.0: cats['exact_float_match']+=1; examples['exact_float_match'].append(r)
    elif worst<5e-3: cats['round_int']+=1; examples['round_int'].append(r)
    elif worst<1e-2: cats['rel_err_1e3']+=1; examples['rel_err_1e3'].append((r,worst))
    elif worst<1e-1: cats['rel_err_1e2']+=1
    else: cats['way_off']+=1
print(cats)
for r in examples['exact_float_match'][:10]:
    gr=json.loads(gold[r['id']]['gold_response']); resp=json.loads(r['response'])
    print('FLOATMATCH', r['id'], r['family'], r['view'], 'gold', gr['answer'], 'model', resp['answer'])
```