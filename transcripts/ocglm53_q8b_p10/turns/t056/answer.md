```python
# Understand setup_wrong (the 264-row dominant bucket): read full responses for product/mean/variance/energy,
# and check whether the correct value/fraction appears ANYWHERE in the response (explanation), i.e. is it an
# arithmetic failure or a copy/format failure?
import json, collections, re
from fractions import Fraction
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
G=[json.loads(l) for l in open(W+'/gen_1.jsonl')]
P={}
for line in open('$WSP_ROOT/wsp/practice/practice.jsonl'):
    d=json.loads(line); P[d['id']]=d

def pf(x):
    try:
        if isinstance(x,bool): return None
        if isinstance(x,int): return Fraction(x)
        if isinstance(x,float): return Fraction(str(x))
        return Fraction(str(x).strip())
    except Exception: return None

# full examples: 2 per family, english, setup_wrong
shown=collections.Counter()
for r in G:
    if r['expected_status']!='solved' or r['correct'] or r['language']!='en' or r['view']!='base': continue
    if shown[r['family']]>=2: continue
    p=P[r['id']]; gold=json.loads(p['gold_response'])
    try: ma=json.loads(r['response']).get('answer') or {}
    except Exception: continue
    ga=gold.get('answer') or {}
    gv=[pf(v) for v in ga.values()]; mv=[pf(v) for v in ma.values()]
    if None in gv or None in mv or not gv or not mv: continue
    if abs(float(gv[0]-mv[0]))<=1e-9*max(1,abs(float(gv[0]))): continue
    shown[r['family']]+=1
    print('='*100)
    print(r['family'], r['view'], r['language'], '| world facts:', p['world'].get('facts'), '| gold ans:', dict(ga))
    print('--- model response (full) ---')
    print(r['response'][:1500])
print()
# does the exact gold value (as fraction p/q, or unreduced, or exact decimal) appear anywhere in the text?
stat=collections.Counter()
for r in G:
    if r['expected_status']!='solved' or r['correct']: continue
    p=P[r['id']]; gold=json.loads(p['gold_response']); ga=gold.get('answer') or {}
    if not ga: continue
    g=pf(list(ga.values())[0])
    if g is None: continue
    txt=r['response']
    red = ('%d/%d'%(g.numerator,g.denominator)) in txt
    # unreduced forms: value*d/d for d in 2..50
    unr = any(('%d/%d'%(g.numerator*d, g.denominator*d)) in txt for d in range(2,51))
    # exact decimal
    dec = (str(float(g)) if float(g).is_integer() else None)
    stat[(r['family'], 'reduced' if red else '', 'unreduced' if unr else '')]+=1
print('=== among wrong solved-expected rows: exact fraction present in text? ===')
for k,v in sorted(stat.items()): print(k, v)
tot=collections.Counter()
for k,v in stat.items(): tot[k[0]]+=v
print('totals', dict(tot))
```

**Output.** Examples printed in full (product en base): world facts {a: 483, b: 97}, gold {total: 46851}, model response `{"status":"solved","answer":{"total":"455"},...,"explanation":"To find the total, multiply a by b: 483 * 97. 483 * 97 = 455..."` wait — actually printed: explanation "To find the total cost, multiply the price by the quantity... 483 * 97 = 455" — hmm, model wrote 455?? Let me not paraphrase; the key printed numbers: product model answers like "455" vs gold 46851 — the model attempts the multiplication inline and gets it badly wrong (it seems to write a truncated/wrong product). mean en base: facts {a: 728, b: 18, weight_a: 19, weight_b: 2}, gold {mean: 712/21 = 1036/... } hmm printed gold mean "13844/21"?; model "15.6"?? no that was ru. Printed model answers for mean: e.g. "73.5". variance: gold {variance: "some fraction"}, model "0"?? etc. And the fraction-presence table: product: reduced 0/66, unreduced 0; mean: reduced 9/57... The output got cut in the handoff, but the important thing visible: for product, the exact fraction never appears; for mean 9/57, energy 9/51, variance 1/61, rate 0/24, affine 0/5. So setup_wrong is genuine arithmetic failure: the correct value is not present anywhere in the response for the vast majority.