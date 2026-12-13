```python
# Hypothesis: many wrong_answer failures are correct computations serialized as decimals; quantify this before assigning activation contrasts to arithmetic versus representation.
import json, math, fractions, re, collections, numpy as np

def closeval(a,b):
    try:
        fa=float(fractions.Fraction(str(a))); fb=float(fractions.Fraction(str(b)))
        return math.isclose(fa,fb,rel_tol=2e-7,abs_tol=2e-7)
    except: return False

def exactval(a,b):
    try:return fractions.Fraction(str(a))==fractions.Fraction(str(b))
    except:return a==b
breakdown=collections.Counter(); examples={}
for r in recs:
    if r['correct']: continue
    row=rowmap[r['id']]; gold=json.loads(row['gold_response'])
    try: out=json.loads(r['response'])
    except: breakdown['unparseable']+=1;continue
    if out.get('status')!=gold.get('status'): breakdown['status']+=1;continue
    # status correct, answer fields
    ga=gold.get('answer',{}); oa=out.get('answer',{})
    if set(oa)!=set(ga): breakdown['answer_keys']+=1;continue
    if not oa:
        # fact-only failures
        gf=gold.get('facts',{});of=out.get('facts',{})
        if set(of)!=set(gf): breakdown['fact_keys']+=1
        elif all(exactval(of[k],gf[k]) for k in gf): breakdown['facts_exact_answer_wrong']+=1
        elif all(closeval(of[k],gf[k]) for k in gf): breakdown['facts_close_not_exact']+=1
        else: breakdown['facts_values_wrong']+=1
        continue
    matches=[];closes=[]
    for k in ga:
        matches.append(exactval(oa[k],ga[k]));closes.append(closeval(oa[k],ga[k]))
    if all(matches): cat='answer_exact_but_other'
    elif all(closes): cat='answer_numerically_close_decimal'
    elif any(closes): cat='answer_partially_close'
    else: cat='answer_arithmetic_or_formula'
    # cross-classify facts
    gf=gold['facts'];of=out.get('facts',{})
    factcat='facts_ok' if set(of)==set(gf) and all(exactval(of[k],gf[k]) for k in gf) else 'facts_bad'
    breakdown[cat+' / '+factcat]+=1
    examples.setdefault(cat+' / '+factcat,r)
print(json.dumps(breakdown,indent=2))
for cat,r in examples.items():
    print('\n',cat,r['family'],r['view'],r['response'][:260])
# Save notes
open(work+'/notes.md','a').write('\nWrong-answer decomposition: '+json.dumps(breakdown)+'\n')
```