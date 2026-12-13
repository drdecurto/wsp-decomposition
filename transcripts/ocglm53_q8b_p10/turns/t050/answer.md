```python
# Recompute the full failure taxonomy from gen_1 (fixing the run-43 format bug), and split
# wrong_answer into "right value, wrong format (decimal vs exact fraction)" vs "wrong value".
import json, collections
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}  # reload to be safe
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

def frac_of(s):
    try: return Fraction(s)
    except Exception: return None

cnt=collections.Counter(); fam=collections.Counter(); view=collections.Counter(); lang=collections.Counter()
fmt_right=0; fmt_wrong=0; val_wrong=0; other_ans=0
rows_fracgold=[]; rows_intgold=[]
for r in G:
    key=tuple(r['failure'])
    cnt[(r['expected_status'],key)]+=1
    if r['failure']:
        fam[(r['family'],key)]+=1; view[(r['view'],key)]+=1; lang[(r['language'],key)]+=1
    if 'wrong_answer' in r['failure']:
        gold=json.loads(P[r['id']]['gold_response'])
        try: mod=json.loads(r['response'])
        except Exception: mod={}
        gv=gold.get('answer',{}); mv=mod.get('answer',{})
        gvals=[frac_of(str(v)) for v in gv.values()]; mvals=[frac_of(str(v)) for v in mv.values()]
        if None in gvals or None in mvals or sorted(gv)!=sorted(mv) or any(v is None for v in mvals):
            other_ans+=1; continue
        if all(abs(a-b)<=1e-9*max(1,abs(a)) for a,b in zip(gvals,mvals)):
            fmt_right+=1   # same value, format differs
        else:
            val_wrong+=1
print('=== failures by (expected_status, failure-tuple) ===')
for k,v in sorted(cnt.items(), key=lambda x:-x[1]): print(k, v)
print('total rows', len(G), 'correct', sum(1 for r in G if r['correct']))
print()
print('=== wrong_answer split: same-value-diff-format', fmt_right, ' wrong-value', val_wrong, ' other', other_ans, '===')
print()
print('=== failures by family ===')
for k,v in sorted(fam.items(), key=lambda x:-x[1]): print(k, v)
print('=== failures by view ===')
for k,v in sorted(view.items(), key=lambda x:-x[1]): print(k, v)
print('=== failures by language ===')
for k,v in sorted(lang.most_common(13)): print(k, v)
# gold answer format stats among solved-expected rows + accuracy by gold format
gfmt=collections.Counter(); acc=collections.Counter()
for r in G:
    if r['expected_status']!='solved': continue
    gold=json.loads(P[r['id']]['gold_response'])
    vals=list(gold.get('answer',{}).values())
    f='frac' if any('/' in str(v) for v in vals) else 'int'
    gfmt[f]+=1; acc[(f,r['correct'])]+=1
print()
print('=== solved-expected rows: gold answer format and accuracy ===')
for k in gfmt: print(k, 'n=', gfmt[k], 'correct=', acc[(k,True)], 'acc=', round(acc[(k,True)]/gfmt[k],3))
```

**Output.** 512 rows, 269 correct (52.5%). Solved-expected: gold `frac` 358 rows, accuracy 0.28; gold `int` 88 rows, accuracy 0.89. Failure tuples: `wrong_answer` 195 (of which 153 same-value-different-format, 36 wrong value, 6 other); `wrong_facts` 18; `wrong_status` 14 (all boundary view); `invalid_json` 6. Fraction-format is by far the dominant failure: ~30% of all rows are "model computed the right number but wrote a decimal instead of the exact fraction".