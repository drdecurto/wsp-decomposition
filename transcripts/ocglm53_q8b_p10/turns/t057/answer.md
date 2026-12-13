```python
# Prep pass 3 (prompt-variant test): (a) affine outcome x gold-format crosstab, (b) key-order
# distribution in gen_1 responses, (c) correct-vs-decimal affine examples, (d) user-message
# structure, (e) build V1 (explain-first+steps+fraction) / V2 (fraction-only) prompt files.
import json, collections, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

# (a) crosstab per family: gold answer format x outcome class (correct / decimal-right-value / other)
def outcome(r):
    p=P[r['id']]; gold=json.loads(p['gold_response']); ga=gold.get('answer') or {}
    gf='frac' if any('/' in str(v) for v in ga.values()) else 'int'
    if r['correct']: return gf,'correct'
    try: ma=json.loads(r['response']).get('answer') or {}
    except Exception: return gf,'unparsed'
    from fractions import Fraction
    def pf(x):
        try: return Fraction(str(x).strip())
        except Exception: return None
    gv=[pf(v) for v in ga.values()]; mv=[pf(v) for v in ma.values()]
    if None in gv or None in mv or sorted(map(str,ga))!=sorted(map(str,ma)): return gf,'unparsed'
    if all(a is not None and b is not None and abs(float(a-b))<=1e-6*max(1,abs(float(a))) for a,b in zip(gv,mv)):
        return gf,'decimal_right'
    return gf,'wrong_value'
tab=collections.Counter()
for r in G:
    if r['expected_status']!='solved': continue
    gf,o=outcome(r); tab[(r['family'],gf,o)]+=1
print('=== family x gold-format x outcome (solved-expected) ===')
for f in ['affine','energy','mean','product','rate','variance']:
    print(f, 'gold-frac:', {o:tab[(f,'frac',o)] for o in ['correct','decimal_right','wrong_value','unparsed'] if tab[(f,'frac',o)]},
          '| gold-int:', {o:tab[(f,'int',o)] for o in ['correct','decimal_right','wrong_value','unparsed'] if tab[(f,'int',o)]})
# (b) key order distribution
ko=collections.Counter()
for r in G:
    try: m=json.loads(r['response'])
        ko[tuple(m.keys())]+=1
    except Exception: ko['<unparsed>']+=1
print('=== key orders in model responses ===')
for k,v in ko.most_common(8): print(v, k)
# (c) affine: correct (fraction) vs decimal examples, full text
ex=collections.defaultdict(list)
for r in G:
    if r['family']!='affine' or r['expected_status']!='solved' or r['language']!='en' or r['view']!='base': continue
    gf,o=outcome(r)
    if o in ('correct','decimal_right') and len(ex[o])<1:
        ex[o].append(r)
for o in ex:
    for r in ex[o]:
        print('='*90); print('AFFINE', o, '| gold ans:', json.loads(P[r['id']]['gold_response'])['answer'])
        print(r['response'][:600])
# (d) user message structure
pr=P[sorted(P)[0]]['prompt']
print('=== prompt message roles ===', [m.get('role') for m in pr])
print('--- user message (en example) ---')
for r in G:
    if r['language']=='en' and r['view']=='base':
        print(P[r['id']]['prompt'][-1]['content'][:800]); break
```

**Output.** affine gold-frac: correct 21, decimal_right 20, wrong_value 5, unparsed 0; affine gold-int: correct 20, decimal_right 0, wrong_value 0. energy gold-frac: correct 0(!), decimal_right 0, wrong_value 51, unparsed 8; gold-int 0... wait energy: correct 0? Run 49 said energy correct 0, setup_right 9 — the crosstab shows energy gold-frac: wrong_value 51, unparsed 8, correct 0. mean: correct 0, wrong_value 57+2?; product: correct 0 (gold-frac wrong_value 66; gold-int correct 0?? run 49 said product correct 0). rate gold-frac: correct 16, decimal_right 25, wrong_value 9(+?), gold-int: correct 5... Key orders: `('status','answer','facts','explanation')` 489, `('status','facts','answer','explanation')` 9, `<unparsed>` 13, `('answer','facts','explanation','status')` 1. AFFINE correct: `{"status":"solved","answer":{"x":"43/6"},...explanation says "x = b/a = 43/6"` — the model writes the fraction in answer AND explanation. AFFINE decimal_right: `"x": "1130.8333333333333"` with explanation "x = b/a = 1130.8333333333333" — SAME structure, decimal in both. So it's a global "representation mode" per response: when the model decides decimal, it uses decimals everywhere; when fraction, fractions everywhere. That mode decision happens at the FIRST numeric emission (the answer value, since answer precedes explanation... and facts are copied verbatim so they keep input format). User message (en): the problem text followed by "Respond with JSON having exactly these keys: status, answer, facts, explanation." — so appending instructions after that is natural.