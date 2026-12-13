```python
# Read only the omitted final attribution code and quantify which answer errors are recoverable by rational formatting.
import os,json,re,collections
from fractions import Fraction
for i in range(40,46):
    p=f'.kq/code_{i}.py'
    if os.path.exists(p):
        print('\n### CODE',i,'\n',open(p).read()[:14000])
        o=f'.kq/out_{i}.json'
        if os.path.exists(o): print('OUT',open(o).read()[:1800])
# Recoverability classes from baseline
rec=collections.Counter(); examples=collections.defaultdict(list)
for r in G:
    if r['correct']: continue
    try:o=json.loads(r['response']); g=json.loads(R[r['id']]['gold_response'])
    except:continue
    ga,oa=g.get('answer',{}),o.get('answer',{})
    cls='other'
    if o.get('status')==g.get('status') and o.get('facts')==g.get('facts') and set(oa)==set(ga):
        eq=[]
        for k in ga:
            try:eq.append(Fraction(str(oa[k]))==Fraction(str(ga[k])))
            except:eq.append(False)
        if all(eq): cls='numeric_equal_bad_format'
        elif len(ga)==1:
            k=next(iter(ga)); gv=str(ga[k]); ov=str(oa.get(k,''))
            if '/' in gv:
                num,den=gv.split('/')
                # output explanation may contain correct unsimplified division
                if re.search(r'(?<!\d)'+re.escape(num)+r'\s*/\s*'+re.escape(den)+r'(?!\d)',r['response']): cls='gold_fraction_in_explanation'
                elif ov.startswith(num):cls='numerator_right'
    rec[(r['family'],cls)]+=1
    if len(examples[cls])<4:examples[cls].append((r['id'],r['response'][-350:]))
print('\nRECOVERABILITY',rec)
for k,v in examples.items():print(k,v[:2])
```