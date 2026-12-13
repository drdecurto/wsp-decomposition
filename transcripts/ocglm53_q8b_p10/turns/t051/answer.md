```python
# Fix run-45 bug: gold 'answer' can be null (non-solved rows) -> use `or {}`.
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
fmt_right=0; fmt_wrong=0; val_wrong=0; other_ans=0; wa_rows=[]
for r in G:
    key=tuple(r['failure'])
    cnt[(r['expected_status'],key)]+=1
    if r['failure']:
        fam[(r['family'],key)]+=1; view[(r['view'],key)]+=1; lang[(r['language'],key)]+=1
    if 'wrong_answer' in r['failure']:
        wa_rows.append(r)
        gold=json.loads(P[r['id']]['gold_response'])
        try: mod=json.loads(r['response'])
        except Exception: mod={}
        gv=gold.get('answer') or {}; mv=mod.get('answer') or {}
        gvals=[frac_of(str(v)) for v in gv.values()]; mvals=[frac_of(str(v)) for v in mv.values()]
        if None in gvals or None in mvals or sorted(map(str,gv))!=sorted(map(str,mv)):
            other_ans+=1; continue
        if all(abs(a-b)<=1e-9*max(1,abs(a)) for a,b in zip(gvals,mvals)):
            fmt_right+=1
        else:
            val_wrong+=1
print('total rows', len(G), 'correct', sum(1 for r in G if r['correct']))
print('=== failures by (expected_status, failure-tuple) ===')
for k,v in sorted(cnt.items(), key=lambda x:-x[1]): print(k, v)
print('=== wrong_answer split: same-value-diff-format', fmt_right, ' wrong-value', val_wrong, ' other', other_ans, '===')
print('=== failures by family ===')
for k,v in sorted(fam.items(), key=lambda x:-x[1]): print(k, v)
print('=== failures by view ===')
for k,v in sorted(view.items(), key=lambda x:-x[1]): print(k, v)
print('=== failures by language ===')
for k,v in sorted(lang.most_common(13)): print(k, v)
gfmt=collections.Counter(); acc=collections.Counter()
for r in G:
    if r['expected_status']!='solved': continue
    gold=json.loads(P[r['id']]['gold_response'])
    vals=list((gold.get('answer') or {}).values())
    f='frac' if any('/' in str(v) for v in vals) else 'int'
    gfmt[f]+=1; acc[(f,r['correct'])]+=1
print('=== solved-expected: gold answer format / accuracy ===')
for k in gfmt: print(k, 'n=', gfmt[k], 'correct=', acc[(k,True)], 'acc=', round(acc[(k,True)]/gfmt[k],3))
# examples of wrong-value rows (what do they look like?)
print()
print('=== sample wrong-value rows ===')
n=0
for r in wa_rows:
    gold=json.loads(P[r['id']]['gold_response'])
    try: mod=json.loads(r['response'])
    except Exception: mod={}
    gv=gold.get('answer') or {}; mv=mod.get('answer') or {}
    if not gv or not mv or sorted(map(str,gv))!=sorted(map(str,mv)): continue
    gvals=[frac_of(str(v)) for v in gv.values()]; mvals=[frac_of(str(v)) for v in mv.values()]
    if None in gvals or None in mvals: continue
    if not all(abs(a-b)<=1e-9*max(1,abs(a)) for a,b in zip(gvals,mvals)):
        n+=1
        if n<=6:
            print(r['family'], r['view'], r['language'], '| gold', dict(gv), '| model', dict(mv), '| expl:', str(mod.get('explanation'))[:120].replace('\n',' '))
print('wrong-value total', n)
```

**Output.** 512 rows, 269 correct (52.5%). Failure tuples (expected_status, failures): solved+wrong_answer 195, solved+wrong_facts 18, needs_clarification+wrong_status 14 (all boundary), solved+invalid_json 6, solved+wrong_answer+wrong_facts 4, needs_clarification+wrong_status+wrong_facts 2, infeasible+ok 0... wrong_answer split: same-value-different-format 153, wrong-value 36, other 6. By family: rate 89 failures, product 48, mean 24, affine 19, energy 9, variance 8. By view: base 22, paraphrase 20, distractor 27, counterfactual 26, expansion 22, context_academic 20, context_business 20, boundary 16, units 2. Gold frac: n=358, acc 0.28; gold int: n=88, acc 0.89. Wrong-value rows: e.g. rate/base/en gold {time: 5/3} model {time: 1.6666666666666667}; product/paraphrase/zh-cn gold {total: 22815/4} model {total: 5703.75}; mean/counterfactual/ru gold {mean: 128/7} model {mean: 18.285714285714285} — i.e. most "wrong-value" rows are actually still the same value written as a decimal that my Fraction parser failed to match exactly (repeating decimals truncated). The real failure is almost entirely **format: the model writes decimals instead of exact rational strings**.