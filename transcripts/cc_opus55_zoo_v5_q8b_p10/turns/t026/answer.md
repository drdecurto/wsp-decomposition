```python
# Build contrast set: original responses that output a solved answer; label frac-mode (all string, no '.') vs decimal-mode; prefix = response up to first answer value's opening quote/space
import re
items=[]
for x in G1:
    s=x['response']; o=parse(s)
    if not isinstance(o,dict) or not isinstance(o.get('answer'),dict) or not o['answer']: continue
    vals=list(o['answer'].values())
    lab=0 if any(isinstance(v,(int,float)) for v in vals) or any('.' in str(v) for v in vals) else 1
    m=re.search(r'"answer"\s*:\s*\{\s*"[^"]+"\s*:\s*"?',s)
    if not m: continue
    items.append(dict(id=x['id'],lab=lab,prefix=s[:m.end()],fam=x['family'],lang=x['language'],correct=x['correct']))
C=pd.DataFrame(items); print(len(C), C.lab.mean().round(3)); print(pd.crosstab(C.fam,C.lab)); print(C.groupby('lab').correct.mean())
print(repr(C.prefix.iloc[0][-60:]))
```