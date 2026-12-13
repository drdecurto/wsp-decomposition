```python
# Hypothesis: wrong_answer dominates; inspect how answers differ from gold (format vs arithmetic)
gold_by_id=dict(zip(df['id'],df['gold_response']))
wa=g1[g1.failure=='wrong_answer']
print(wa.family.value_counts().to_dict(), wa.view.value_counts().to_dict())
for _,r in wa.sample(4,random_state=0).iterrows():
    gr_=json.loads(gold_by_id[r.id]) if isinstance(gold_by_id[r.id],str) else gold_by_id[r.id]
    print('---',r.family,r.view,r.language)
    try: print('MODEL ans:', json.loads(r.response).get('answer'))
    except Exception: print('MODEL raw:', r.response[:200])
    print('GOLD  ans:', gr_['answer'])
```