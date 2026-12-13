Crucial question: does the grader accept arithmetic expressions like "14740 * 4 / 5 / 26" that evaluate exactly to the gold rational? Let me check those rows' grades.```python
# Check grades of expression-style answers; sub-bucket the solved-row failures precisely
import json, collections, re
from fractions import Fraction
WORK='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
rows=[json.loads(l) for l in open('$WSP_ROOT/wsp/practice/practice.jsonl')]
byid={r['id']:r for r in rows}
def pm(t):
    for c in [t.strip(), t.strip()[:t.strip().rfind('}')+1]]:
        try: return json.loads(c)
        except: pass
    return None
def fv(s):
    try: return Fraction(str(s).strip())
    except: return None
def evalexp(s):
    try:
        s=str(s).replace(' ','')
        if re.fullmatch(r'[\d+\-*/().]+',s):
            v=eval(s)
            return Fraction(v).limit_denominator(10**12)
    except: return None
    return None
cnt=collections.Counter(); ex_rows=[]
for g in G:
    m=pm(g['response'])
    if not m or g['expected_status']!='solved': continue
    ma=m.get('answer') or {}
    if not ma: continue
    pr=byid[g['id']]; gold=json.loads(pr['gold_response']); ga=gold['answer']
    if set(ma)!=set(ga): continue
    for k,v in ma.items():
        s=str(v); gv=fv(ga[k])
        if '*' in s or (' ' in s.strip()) or '(' in s:
            ev=evalexp(s)
            cnt['expr_exact' if (ev is not None and gv is not None and ev==gv) else 'expr_not_exact']+=1
            ex_rows.append((g['correct'],g['failure'],s[:40],str(ga[k])[:25],pr['family']))
        elif fv(s) is not None and gv is not None:
            if fv(s)==gv: cnt['plain_exact']+=1
            elif abs(float(fv(s))-float(gv))<1e-6*max(1,abs(float(gv))): cnt['plain_rounded']+=1
            elif abs(float(fv(s))-float(gv))<0.03*max(1,abs(float(gv))): cnt['plain_near']+=1
            else: cnt['plain_wrong']+=1
        else: cnt['unparseable_val']+=1
print('VALUE BUCKETS (solved rows):',dict(cnt.most_common()))
print('EXPRESSION rows (correct, failure, model, gold, fam):')
for x in ex_rows[:14]: print('  ',x)
```