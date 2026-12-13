```python
# Inspect wrong_status and wrong_facts: which views/statuses, and what differs
ws=g1[g1.failure=='wrong_status']
def st(r):
    try: return json.loads(r)['status']
    except Exception: return 'PARSE'
print('wrong_status: view', ws.view.value_counts().to_dict(), '| exp', ws.expected_status.value_counts().to_dict(), '| got', ws.response.map(st).value_counts().to_dict())
print('boundary acc:', g1[g1.view=='boundary'].correct.mean(), 'n', (g1.view=='boundary').sum(), g1[g1.view=='boundary'].failure.value_counts().to_dict())
wf=g1[g1.failure=='wrong_facts']
print('wrong_facts views', wf.view.value_counts().to_dict())
for _,r in wf.head(3).iterrows():
    gr_=json.loads(gold_by_id[r.id])
    try: mf=json.loads(r.response)['facts']
    except Exception: mf=None
    diff={k:(mf.get(k) if isinstance(mf,dict) else None, v) for k,v in gr_['facts'].items() if not isinstance(mf,dict) or str(mf.get(k))!=str(v)}
    print(r.view, r.language, 'diffs(model,gold):', str(diff)[:250])
```