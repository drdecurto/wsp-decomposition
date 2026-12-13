```python
import json
from fractions import Fraction
rows=[json.loads(l) for l in open('gen_1.jsonl')]
gold={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line); gold[r['id']]=r

def pnum(v):
    if isinstance(v,(int,float)): 
        try: return Fraction(v).limit_denominator(10**9)
        except: return None
    if isinstance(v,str):
        s=v.strip().replace(',','')
        try:
            if '/' in s:
                a,b=s.split('/',1); return Fraction(int(a),int(b))
            return Fraction(s)
        except Exception: 
            try: return Fraction(s)
            except: return None
    return None

# For 'close' cases, compute denom of gold vs model
from collections import Counter
gold_den=Counter(); model_den=Counter()
close_rows=[]
for r in rows:
    if r['failure']!='wrong_answer': continue
    g=gold[r['id']]; gr=json.loads(g['gold_response']); resp=json.loads(r['response'])
    ga=gr.get('answer',{}); ma=resp.get('answer',{})
    if set(ga)!=set(ma): continue
    for k in ga:
        gf=pnum(ga[k]); mf=pnum(ma[k])
        if gf is None or mf is None: continue
        if gf==mf:
            gold_den[gf.denominator]+=1
            model_den[str(ma[k]).count('.')]+=1
            close_rows.append((r['id'],k,ga[k],ma[k]))
print('n exact-equal wrong_answer rows:', len(close_rows))
print(Counter(x[2] for x in close_rows).most_common(5))
# Print model strings that were judged wrong despite equality
for x in close_rows[:20]: print(x)
```