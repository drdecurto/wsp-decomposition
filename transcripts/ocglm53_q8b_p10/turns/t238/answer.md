```python
# Quantify precisely on gen_1: wrong_answer split into decimal-format vs true value errors; boundary status/facts errors
import json, os, re, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
prac={}
for l in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    r=json.loads(l); prac[r['id']]=r
g1=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
def PF(s):
    s=str(s).strip()
    try:
        if '/' in s:
            a,b=s.split('/'); return Fraction(int(a),int(b))
        return Fraction(s)
    except Exception: return None
sub=collections.Counter(); ex=collections.defaultdict(list)
bstat=collections.Counter(); bfact=collections.Counter()
for r in g1:
    gold=json.loads(prac[r['id']]['gold_response'])
    try: m=json.loads(r['response'])
    except Exception: sub['unparse']+=1; continue
    if r['correct']: sub['CORRECT']+=1; continue
    # answer analysis
    if r['failure']=='wrong_answer' and gold['status']=='solved':
        close=True; exact=True
        for k,v in gold['answer'].items():
            mv=m.get('answer',{}).get(k) if isinstance(m.get('answer'),dict) else None
            g=PF(v); mm=PF(mv) if mv is not None else None
            if mm is None or g is None: close=False; exact=False; break
            if mm!=g: exact=False
            if abs(mm-g) > abs(g)*Fraction(1,10**9)+Fraction(1,10**9): close=False
        if close and not exact: sub['wa_fmt_decimal']+=1; ex['fmt'].append((r['id'],str(gold['answer']),str(m.get('answer'))))
        elif close and exact: sub['wa_exact_but_failed?']+=1
        else: sub['wa_value_wrong']+=1
    elif r['failure']=='wrong_answer': sub['wa_nonsolved']+=1
    else: sub[r['failure'] or 'other']+=1
    if r['view']=='boundary':
        gs=gold['status']; ms=m.get('status')
        bstat[(gs,ms)]+=1
        gf=gold['facts']; mf=m.get('facts',{}) if isinstance(m.get('facts'),dict) else {}
        missk=[k for k,v in gf.items() if v is None]
        for k in missk:
            v=mf.get(k,'ABSENT')
            bfact[str(v)[:12]]+=1
print('gen_1 n=512'); [print(' ',k,v) for k,v in sub.most_common()]
print(); print('boundary gold_status -> model_status:'); [print(' ',k,v) for k,v in bstat.most_common()]
print(); print('boundary missing-fact value counts:'); [print(' ',k,v) for k,v in bfact.most_common()]
print(); print('fmt examples:');
for i,(i_,g,a) in enumerate(ex['fmt'][:6]): print(' ',i_,'gold',g,'model',a)
```