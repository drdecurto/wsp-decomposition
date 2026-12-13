```python
import json, collections
from fractions import Fraction
p='$WSP_ROOT/wsp/runs/ink2_v5_q8b_p10/work/'
rows={}
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r['split']=='practice': rows[r['id']]=r
lines=[json.loads(l) for l in open(p+'gen_1.jsonl')]
def f(s):
    try: return Fraction(str(s))
    except Exception:
        try: return Fraction(str(float(s)))
        except Exception: return None
# wrong_facts: is answer and status correct?
wf_ans_ok=0; wf_status_ok=0; wf_both=0
for l in lines:
    if l['failure']!='wrong_facts': continue
    gold=json.loads(rows[l['id']]['gold_response'])
    try: model=json.loads(l['response'])
    except Exception: continue
    ga=gold['answer']; ma=model.get('answer',{})
    aok = set(ga)==set(ma) and all(f(ga[k])==f(ma[k]) for k in ga)
    sok = gold['status']==model.get('status')
    wf_ans_ok += aok; wf_status_ok += sok; wf_both += (aok and sok)
print('wrong_facts with answer correct:', wf_ans_ok, 'status correct:', wf_status_ok, 'both:', wf_both, 'of', sum(1 for l in lines if l['failure']=='wrong_facts'))
# wrong_status: is answer correct?
ws_ans=0; ws_facts=0
for l in lines:
    if l['failure']!='wrong_status': continue
    gold=json.loads(rows[l['id']]['gold_response'])
    try: model=json.loads(l['response'])
    except Exception: continue
    ga=gold['answer']; ma=model.get('answer',{})
    aok = gold['status']=='solved' and set(ga)==set(ma) and all(f(ga[k])==f(ma[k]) for k in ga)
    ws_ans += aok
print('wrong_status with answer correct:', ws_ans)
# cut_at_max_tokens: what do they look like
for l in lines:
    if l['failure']=='cut_at_max_tokens':
        print('CUT', l['family'], l['view'], l['language'], 'completion_tokens', l['completion_tokens'])
```