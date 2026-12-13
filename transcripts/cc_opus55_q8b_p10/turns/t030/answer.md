```python
# Hypothesis: boundary failures are driven by writing "?" instead of null for missing facts; count.
b=gd[gd.view=='boundary'].copy()
def facts_of(r):
    try: return json.loads(r).get('facts')
    except: return None
b['q']=b.response.map(lambda r: isinstance(facts_of(r),dict) and any(v=='?' for v in facts_of(r).values()))
b['nul']=b.response.map(lambda r: isinstance(facts_of(r),dict) and any(v is None for v in facts_of(r).values()))
b['st']=b.response.map(lambda r: (json.loads(r).get('status') if r.strip().startswith('{') and facts_of(r) is not None else 'bad'))
print(pd.crosstab(b.q, b.failure.astype(str)).to_string()); print('null used',b.nul.sum())
print(pd.crosstab(b.expected_status, b.st).to_string())
```