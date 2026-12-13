```python
# Inspect remaining failures at strength 2: boundary statuses and remaining wrong_facts values
s2=pd.DataFrame([json.loads(l) for l in open('gen_4_s2.jsonl')])
b2=s2[s2.view=='boundary']; print(b2.failure.value_counts(dropna=False).to_dict())
c=Counter()
for _,r in b2[b2.failure=='wrong_status'].iterrows():
    try: c[(r.expected_status,json.loads(r.response)['status'])]+=1
    except Exception: c[(r.expected_status,'PARSE')]+=1
print(c)
for _,r in b2[b2.failure=='wrong_facts'].head(4).iterrows():
    gr_=json.loads(gold_by_id[r.id]); o=json.loads(r.response)['facts']
    print(r.language, {k:(o.get(k),v) for k,v in gr_['facts'].items() if str(o.get(k))!=str(v)})
```