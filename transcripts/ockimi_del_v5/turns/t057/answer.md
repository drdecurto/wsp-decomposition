```python
# Determine how many generated answers are already numerically correct but rejected solely for representation/facts, to target edits with measurable upside.
from fractions import Fraction
summary=Counter(); potential=[]
for r in g1:
    if r['correct']:continue
    o=tryjson(r['response']);g=parsegold(r)
    ga=g.get('answer',{});oa=o.get('answer',{}) if isinstance(o,dict) else {}
    if ga and oa and set(ga)==set(oa):
        eq=True; close=True
        for k,v in ga.items():
            try:
                fv=Fraction(str(v));fo=Fraction(str(oa[k]))
                if fv!=fo:eq=False
                if abs(float(fv)-float(fo))>1e-6*max(1,abs(float(fv))):close=False
            except:eq=False;close=False
        if eq:summary['exact_answer_but_other']+=1
        if close:
            summary['close_answer']+=1
            # status/facts/schema may still fail
            if o.get('status')==g.get('status') and o.get('facts')==g.get('facts'):
                summary['close_status_facts_ok']+=1;potential.append(r)
print(summary)
print('potential',[(r['id'],r['family'],r['language'],r['failure'],parsegold(r)['answer'],tryjson(r['response'])['answer']) for r in potential[:30]])
# More permissive facts numeric-equivalent and null/? corrections
pot2=[]
for r in g1:
    if r['correct']:continue
    o=tryjson(r['response']);g=parsegold(r)
    if o.get('status')!=g.get('status'):continue
    ga=g.get('answer',{});oa=o.get('answer',{})
    if not ga or set(ga)!=set(oa):continue
    close=True
    for k,v in ga.items():
        try:
            if abs(float(Fraction(str(v)))-float(Fraction(str(oa[k]))))>1e-5*max(1,abs(float(Fraction(str(v))))):close=False
        except:close=False
    if close:pot2.append(r)
print('close regardless facts',len(pot2),Counter(r['failure'] for r in pot2),Counter(r['family'] for r in pot2))
```