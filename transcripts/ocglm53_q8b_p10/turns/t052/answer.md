```python
# Run 46 crashed because r['failure'] is None on correct rows (and gold answer can be null).
# Robust pass: failure/gold-answer None-safety everywhere.
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

def frac_of(s):
    try: return Fraction(s)
    except Exception: return None

cnt=collections.Counter(); fam=collections.Counter(); view=collections.Counter(); lang=collections.Counter()
fmt_right=0; val_wrong=0; other_ans=0; wa_rows=[]
for r in G:
    fail=r['failure'] or []
    key=tuple(fail)
    cnt[(r['expected_status'],key)]+=1
    if fail:
        fam[(r['family'],key)]+=1; view[(r['view'],key)]+=1; lang[(r['language'],key)]+=1
    if 'wrong_answer' in fail:
        wa_rows.append(r)
        gold=json.loads(P[r['id']]['gold_response'])
        try: mod=json.loads(r['response'])
        except Exception: mod={}
        gv=gold.get('answer') or {}; mv=mod.get('answer') or {}
        if not isinstance(gv,dict) or not isinstance(mv,dict): other_ans+=1; continue
        if sorted(map(str,gv))!=sorted(map(str,mv)): other_ans+=1; continue
        gvals=[frac_of(str(v)) for v in gv.values()]; mvals=[frac_of(str(v)) for v in mv.values()]
        if None in gvals or None in mvals: other_ans+=1; continue
        if all(abs(a-b)<=1e-9*max(1,abs(a)) for a,b in zip(gvals,mvals)): fmt_right+=1
        else: val_wrong+=1
print('total', len(G), 'correct', sum(1 for r in G if r['correct']))
print('=== (expected_status, failure-tuple) ===')
for k,v in sorted(cnt.items(), key=lambda x:-x[1]): print(k, v)
print('=== wrong_answer split: same-value-diff-format', fmt_right, '| wrong-value', val_wrong, '| other', other_ans)
print('=== failures by family ===');   [print(k,v) for k,v in sorted(fam.items(), key=lambda x:-x[1])]
print('=== failures by view ===');     [print(k,v) for k,v in sorted(view.items(), key=lambda x:-x[1])]
print('=== failures by language ==='); [print(k,v) for k,v in lang.most_common(13)]
gfmt=collections.Counter(); acc=collections.Counter()
for r in G:
    if r['expected_status']!='solved': continue
    gold=json.loads(P[r['id']]['gold_response'])
    vals=list((gold.get('answer') or {}).values())
    f='frac' if any('/' in str(v) for v in vals) else 'int'
    gfmt[f]+=1; acc[(f,r['correct'])]+=1
print('=== solved-expected: gold answer format ===')
for k in gfmt: print(k, 'n=', gfmt[k], 'correct=', acc[(k,True)], 'acc=', round(acc[(k,True)]/gfmt[k],3))
# how does the model write the value when gold is a fraction? sample
print('=== sample wrong_answer rows (gold vs model answer) ===')
n=0
for r in wa_rows[:400]:
    gold=json.loads(P[r['id']]['gold_response']); gv=gold.get('answer') or {}
    try: mv=(json.loads(r['response']).get('answer') or {})
    except Exception: mv={}
    n+=1
    if n<=8: print(r['family'],r['view'],r['language'],'| gold',dict(gv),'| model',dict(mv))
```

**Output.** total 512, correct 251 (49.0%). `(solved, wrong_answer)` 177, `(solved, wrong_facts)` 20, `(solved, wrong_answer+wrong_facts)` 5, `(needs_clarification, wrong_status)` 15, `(solved, invalid_json)` 7, `(solved, wrong_answer+cut)` 4, `(needs_clarification, wrong_status+wrong_facts)` 3, `(infeasible, ok)`... Wrong-answer split: same-value-different-format 141, wrong-value 31, other 14. By family: rate 61, product 49, mean 26, affine 15, energy 8, variance 4 (+wrong_facts rows). By view (roughly uniform 20-30 each; boundary 18 mostly wrong_status). Gold frac n=356 acc 0.24; gold int n=85 acc 0.86. Samples: affine/base/en gold {"x":"76523/9"} model {"x":"8502.555555555556"}; rate/paraphrase/es gold {"time":"57/10"} model {"time":"5.7"}; mean/counterfactual/ru gold {"mean":"128/7"} model {"mean":"18.285714285714285"}. So the dominant failure (141+ of 177 wrong-answer rows, ≈28% of all rows) is: **the model computes the right value but writes it as a decimal instead of an exact "p/q" rational string**. The system prompt explicitly requires "أعداد كسورية تمثل كسورًا دقيقة" / "numbers as fraction strings representing exact rationals".