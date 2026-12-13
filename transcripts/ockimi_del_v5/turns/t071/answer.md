```python
# Finish recovering the last experiment and classify exact-answer vs arithmetic/formatting failures.
import os,json,re,collections
from fractions import Fraction
for i in range(43,46):
    p=f'.kq/code_{i}.py'
    if os.path.exists(p):
        print('\nCODE',i,open(p).read()[:10000])
        o=f'.kq/out_{i}.json'
        if os.path.exists(o): print('OUT',open(o).read()[:4000])
rec=collections.Counter(); examples=collections.defaultdict(list)
for r in G:
    if r['correct']: continue
    try:o=json.loads(r['response']); gg=json.loads(R[r['id']]['gold_response'])
    except:continue
    ga,oa=gg.get('answer',{}),o.get('answer',{})
    cls='other'
    if o.get('status')==gg.get('status') and o.get('facts')==gg.get('facts') and set(oa)==set(ga):
        eq=[]
        for k in ga:
            try:eq.append(Fraction(str(oa[k]))==Fraction(str(ga[k])))
            except:eq.append(False)
        if all(eq): cls='numeric_equal_bad_format'
        elif len(ga)==1:
            k=next(iter(ga)); gv=str(ga[k]); ov=str(oa.get(k,''))
            if '/' in gv:
                num,den=gv.split('/')
                if re.search(r'(?<!\d)'+re.escape(num)+r'\s*/\s*'+re.escape(den)+r'(?!\d)',r['response']): cls='gold_fraction_in_explanation'
                elif ov.startswith(num):cls='numerator_right'
    rec[(r['family'],cls)]+=1
    if len(examples[cls])<3:examples[cls].append((r['id'],r['response'][-300:]))
print('RECOVERABILITY')
for k,v in sorted(rec.items()):print(k,v)
for k,v in examples.items():print('\n',k,v[:2])
```