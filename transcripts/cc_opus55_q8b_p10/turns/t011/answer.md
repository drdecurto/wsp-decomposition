```python
# Hypothesis: much of wrong_answer = decimal (non-exact) answers; quantify answer format among wrong vs right.
import re
def ans_vals(resp):
    try: j=json.loads(resp); return list(j.get('answer',{}).values()) if isinstance(j.get('answer'),dict) else None
    except: return None
def fmt(v):
    s=str(v)
    if '.' in s: return 'decimal'
    if '/' in s: return 'frac'
    if re.fullmatch(r'-?\d+',s): return 'int'
    return 'other'
gd['fmts']=gd.response.map(lambda r: tuple(sorted(set(fmt(v) for v in (ans_vals(r) or [])))))
gd['strnum']=gd.response.map(lambda r: '"answer": {' in r and bool(re.search(r'"answer":\s*\{[^}]*:\s*-?\d',r)))
print(pd.crosstab(gd.fmts, gd.failure.fillna('ok')).to_string())
# gold answer formats
gd['goldfmt']=gd.id.map(lambda i: tuple(sorted(set(fmt(v) for v in json.loads(byid.loc[i].gold_response)['answer'].values()))))
print(pd.crosstab(gd.goldfmt, gd.fmts).to_string())
```