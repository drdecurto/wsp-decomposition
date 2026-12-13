

```python
# H: robustly re-categorize using grader's own 'failure' label + sub-classify format vs genuine errors
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json
from fractions import Fraction
rows=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
gold_by_id={}
for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl'):
    r=json.loads(l); gold_by_id[r['id']]=r
def is_true(x): return x is True or x=='True'
def parse_num(s):
    if s is None: return None
    if isinstance(s,bool): return None
    if isinstance(s,(int,)): return Fraction(s)
    if isinstance(s,float): return Fraction(str(s))  # exact decimal
    s=str(s).strip()
    if s in ('?','null','None',''): return None
    try: return Fraction(s)
    except: pass
    try: return Fraction(str(float(s)))
    except: return None
# sub-classify
sub=Counter()
fmt_ans=0; true_ans_err=0; fmt_facts_int=0; fmt_facts_other=0
ex_facts=[]; ex_ansfmt=[]; ex_anserr=[]; ex_status=[]
n_wrong=sum(0 if is_true(r['correct']) else 1 for r in rows)
print('total wrong', n_wrong, 'n', len(rows))
for row in rows:
    if is_true(row['correct']): continue
    g=json.loads(gold_by_id[row['id']]['gold_response'])
    fl=row.get('failure')
    sub[fl]+=1
    try:
        resp=json.loads(row['response'])
    except:
        continue
    if fl=='wrong_facts':
        # check if only difference is int vs string (format)
        rf=resp.get('facts'); gf=g.get('facts')
        if isinstance(rf,dict) and isinstance(gf,dict):
            ok=True
            for k in set(rf)|set(gf):
                rv,gv=rf.get(k),gf.get(k)
                if rv==gv: continue
                # numeric int vs string?
                if isinstance(gv,str) and isinstance(rv,(int,float)) and not isinstance(rv,bool):
                    if parse_num(rv)==parse_num(gv): continue
                if isinstance(gv,(int,float)) and isinstance(rv,str):
                    if parse_num(rv)==parse_num(gv): continue
                ok=False; break
            if ok: fmt_facts_int+=1
            else:
                fmt_facts_other+=1
                if len(ex_facts)<3: ex_facts.append((row['id'],row['view'],rf,gf))
        else:
            fmt_facts_other+=1
            if len(ex_facts)<3: ex_facts.append((row['id'],row['view'],rf,gf))
    elif fl=='wrong_answer':
        ra=resp.get('answer',{}); ga=g.get('answer',{})
        allclose=True; anydiff=False
        for k in set(ra)|set(ga):
            rv,gva=ra.get(k),ga.get(k)
            if parse_num(rv)==parse_num(gva): continue
            anydiff=True
            # is it a decimal/float that is numerically within tiny of gold rational?
            if isinstance(gva,str) and isinstance(rv,str):
                try:
                    if abs(float(parse_num(rv))-float(parse_num(gva)))<=1e-9*max(1,abs(float(parse_num(gva)))): continue
                except: pass
            allclose=False
        if not anydiff: allclose=True
        if allclose: fmt_ans+=1
        else:
            true_ans_err+=1
            if len(ex_anserr)<5: ex_anserr.append((row['id'],row['language'],row['view'],row['family'],ra,ga))
    elif fl=='wrong_status':
        if len(ex_status)<5: ex_status.append((row['id'],row['view'],row['family'],resp.get('status'),g.get('status'),row['response'][:150]))
print('failure labels:', sub)
print('wrong_facts: int-vs-string format =', fmt_facts_int, ' other =', fmt_facts_other)
print('wrong_answer: right-value-wrong-format =', fmt_ans, ' truly-wrong-value =', true_ans_err)
print('\nfacts other examples:'); [print(e) for e in ex_facts]
print('\nans truly wrong examples:'); [print(e) for e in ex_anserr]
print('\nstatus examples:'); [print(e) for e in ex_status]
```