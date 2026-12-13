```python
# Split pass-2 results by variant A (order+derive) vs B (fractions only), paired with pass1
G2=pd.DataFrame([json.loads(l) for l in open('gen_2.jsonl')]); G2['correct']=G2.correct.astype(str)=='True'
G2['var']=['A']*256+['B']*256 if len(G2)==512 else None
base1=gd.set_index('id').correct
for v in 'AB':
    s=G2[G2['var']==v]; b=base1.loc[s.id].values
    print(v, s.correct.mean().round(3), 'orig',b.mean().round(3), s.failure.value_counts().to_dict())
    print(s.groupby('family').correct.mean().round(2).to_dict())
# key order in A
print(G2[G2['var']=='A'].response.iloc[3][:500])
```