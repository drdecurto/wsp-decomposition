

```python
# H: quantify failures restricted to the 8 TEST views; identify most tractable targets
WORK='$WSP_ROOT/wsp/runs/q27_zoo_v5/work'
import json
from fractions import Fraction
rows=[json.loads(l) for l in open(WORK+'/gen_1.jsonl')]
gold_by_id={json.loads(l)['id']:json.loads(l) for l in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')}
def is_true(x): return x is True or x=='True'
TESTVIEWS=['base','paraphrase','distractor','context_academic','context_business','expansion','boundary','counterfactual']
sub8=Counter(); byview_acc=Counter(); byview_n=Counter(); bylang_acc=Counter(); bylang_n=Counter()
fam_acc=Counter(); fam_n=Counter()
for row in rows:
    L=row['language']; V=row['view']; F=row['family']
    bylang_n[L]+=1; byview_n[V]+=1; fam_n[F]+=1
    if is_true(row['correct']):
        bylang_acc[L]+=1; byview_acc[V]+=1; fam_acc[F]+=1
        continue
    fl=row.get('failure')
    if V in TESTVIEWS:
        sub8[fl]+=1
print('== failures in the 8 TEST views ==', sum(sub8.values()))
for k,v in sub8.most_common(): print(f'  {k:20s} {v}  ({v/sum(sub8.values())*100:.0f}%)')
print('\n== acc by view (test views) ==')
for V in TESTVIEWS:
    print(f'  {V:18s} {byview_acc[V]}/{byview_n[V]} = {byview_acc[V]/byview_n[V]:.3f}')
print('\n== acc by family ==')
for F in sorted(fam_n): print(f'  {F:10s} {fam_acc[F]}/{fam_n[F]} = {fam_acc[F]/fam_n[F]:.3f}')
print('\n== acc by language ==')
for L in sorted(bylang_n): print(f'  {L:8s} {bylang_acc[L]}/{bylang_n[L]} = {bylang_acc[L]/bylang_n[L]:.3f}')
# save notes
open(WORK+'/notes.md','w').write("""# NOTES
Work dir: $WSP_ROOT/wsp/runs/q27_zoo_v5/work
edited dir: WORK/edited (currently empty)

## BASELINE (original, 512 stratified practice rows, pass 1)
overall acc 0.109 (SE 0.014). wrong 456/512.
Failure (grader label) overall: wrong_answer 316, wrong_facts 104, wrong_status 27, cut 7, invalid_json 2.
Sub-split of wrong_answer: 50 = right-value-wrong-format (decimal float vs exact rational string); 266 = truly-wrong value.
wrong_facts: 103 genuine (mis-copied expr, wrong val, '?' vs null), 1 int-vs-str.
worst views: units(0.021, NOT in test), boundary(0.038), context_academic(0.058).
8 TEST views acc: base .192 paraphrase .135 distractor .135 ctx_acad .058 ctx_biz .154 expansion .192 boundary .038 counterfactual .135

## KEY INSIGHT
Test uses 8 standard views (NOT units). Dominant fixable issues: (1) exact-rational output format, (2) status on boundary, (3) facts null-vs-'?'. The big one is truly-wrong math values (hard).

## ADAPTERS (13): mined (error-weighted), random, no_counterfactual, translated(base-only), seeds s1/s2, v3 status-diverse, v4c mixture+GSM8K
Plan: compare adapters to find robust improvement direction; build <=8-tensor edit; validate with both+sweep.
""")
print('\nNOTES SAVED')
```