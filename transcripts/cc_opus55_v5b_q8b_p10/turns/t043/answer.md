```python
# Quantify: wrong_answer cases where the decimal value ~= gold rational (format failure) vs truly wrong
from fractions import Fraction
Pid={r['id']:r for r in P_}
def parse(s):
    try: return json.loads(s)
    except Exception: return None
def num(v):
    try:
        if isinstance(v,str) and '/' in v: a,b=v.split('/'); return float(Fraction(int(a),int(b)))
        return float(v)
    except Exception: return None
cnt={'close_nonexact':0,'far':0,'other':0}; ex=[]
for _,r in g1[g1.failure=='wrong_answer'].iterrows():
    o=parse(r.response); gd=parse(Pid[r.id]['gold_response'])
    if not o or not isinstance(o.get('answer'),dict): cnt['other']+=1; continue
    ok=True
    for k,v in gd['answer'].items():
        a=num(o['answer'].get(k)); b=num(v)
        if a is None or b is None or abs(a-b)>1e-6*max(1,abs(b)): ok=False
    cnt['close_nonexact' if ok else 'far']+=1
    if ok and len(ex)<3: ex.append((o['answer'],gd['answer']))
print(cnt, ex)
print(Pid[g1.id[0]]['gold_response'][:300])
```