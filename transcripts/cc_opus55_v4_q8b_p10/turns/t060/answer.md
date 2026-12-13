```python
# needs_clarification->solved at s2: did the model put null in facts yet still say solved? Show status/facts/answer excerpt
for _,r in b2[(b2.failure=='wrong_status')&(b2.expected_status=='needs_clarification')].head(5).iterrows():
    o=json.loads(r.response); gr_=json.loads(gold_by_id[r.id]); miss=[k for k,v in gr_['facts'].items() if v is None]
    print(r.language,r.family,'miss',miss,'model',{k:o['facts'].get(k) for k in miss},'ans',o.get('answer'))
print(b2[(b2.failure=='wrong_status')].family.value_counts().to_dict(), b2.groupby('family').failure.apply(lambda s:s.isna().mean()).round(2).to_dict())
```