```python
# Separate arithmetic/semantic errors from exact-rational formatting errors in the baseline.
from fractions import Fraction
import re, math

def parse_num(x):
    try:
        if isinstance(x,(int,float)): return float(x)
        s=str(x).strip()
        if '/' in s and re.fullmatch(r'[-+]?\d+\s*/\s*[-+]?\d+',s):
            a,b=s.split('/'); return float(Fraction(int(a),int(b)))
        return float(s)
    except Exception: return None

def close_answer(resp,gold):
    try:
        a=json.loads(resp).get('answer',{}); b=json.loads(gold).get('answer',{})
        if set(a)!=set(b): return False
        for k in b:
            x,y=parse_num(a[k]),parse_num(b[k])
            if x is None or y is None or not math.isclose(x,y,rel_tol=2e-3,abs_tol=2e-3): return False
        return True
    except Exception:return False
summary=collections.defaultdict(lambda:collections.Counter())
examples=collections.defaultdict(list)
for x in g:
    r=byid[x['id']]; c=x['correct']; approx=close_answer(x['response'],r['gold_response'])
    cat='correct' if c else ('approx_value_but_not_exact' if approx else x['failure'])
    summary[r['family']][cat]+=1;summary['ALL'][cat]+=1
    if not c and len(examples[cat])<4:examples[cat].append((r,x))
for k,v in summary.items():print(k,v)
print('\nCorrect family baseline:',{k:round(v['correct']/sum(v.values()),3) for k,v in summary.items() if k!='ALL'})
for cat in ['approx_value_but_not_exact','wrong_answer','wrong_facts','wrong_status']:
 print('\nEXAMPLES',cat)
 for r,x in examples[cat][:3]:
  print(r['family'],r['view'],'OUT',short(x['response'],330),'GOLD',short(r['gold_response'],240))
# Response surface diagnostics: answer numeric notation and explanation verbosity.
print('\nNotation among wrong_answer',collections.Counter(('fraction' if '/' in json.loads(x['response']).get('answer',{}).values().__str__() else 'decimal/other') for x in g if x['failure']=='wrong_answer' and x['response'].startswith('{')))
```