```python
# Classify original wrong answers: close-decimal (format/precision) vs arithmetic error
from fractions import Fraction
def tofrac(s):
    try:
        s=str(s).strip()
        if '/' in s: p,q=s.split('/'); return Fraction(p.strip())/Fraction(q.strip())
        return Fraction(s)
    except Exception: return None
def classify(Gl):
    cnt=collections.Counter()
    for g in Gl:
        if g['failure']!='wrong_answer': continue
        try: out=json.loads(g['response'].strip().strip('`').replace('json\n','',1))
        except Exception: cnt['parse']+=1; continue
        gold=json.loads(byid[g['id']]['gold_response'])['answer']
        for k,v in gold.items():
            o=out.get('answer',{}).get(k) if isinstance(out.get('answer'),dict) else None
            fo,fg=tofrac(o),tofrac(v)
            if fo is None or fg is None: cnt['nonnum']+=1
            elif fo==fg: cnt['eq']+=1
            elif abs(fo-fg)<=abs(fg)*1e-6: cnt['close_rounding']+=1
            elif abs(fo-fg)<=abs(fg)*1e-2: cnt['within1pct']+=1
            else: cnt['far']+=1
    return cnt
print(classify(G))
print(collections.Counter((g['family'],g['correct']) for g in G))
```