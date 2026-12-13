```python
# Categorize wrong answers: decimal approx of correct value vs truly wrong value
from fractions import Fraction
def parse(s):
    try: return json.loads(s[s.find('{'):s.rfind('}')+1])
    except: return None
cat=Counter(); byfam=Counter()
for x in g:
    if x['failure']!='wrong_answer': continue
    r=gd.loc[x['id']]; gold=json.loads(r.gold_response)['answer']; resp=parse(x['response'])
    if not resp or not isinstance(resp.get('answer'),dict): cat['noparse']+=1; continue
    kinds=[]
    for kk,gv in gold.items():
        v=resp['answer'].get(kk); gvf=Fraction(gv)
        try: vf=Fraction(str(v))
        except: kinds.append('unparse'); continue
        if vf==gvf: kinds.append('ok')
        elif abs(float(vf)-float(gvf))<=1e-3*max(1,abs(float(gvf))): kinds.append('decimal_approx')
        else: kinds.append('wrongval')
    c='wrongval' if 'wrongval' in kinds else ('decimal_approx' if 'decimal_approx' in kinds else ('unparse' if 'unparse' in kinds else 'ok?'))
    cat[c]+=1; byfam[(r.family,c)]+=1
print(cat); print(sorted(byfam.items()))
```