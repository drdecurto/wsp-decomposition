```python
# Boundary view breakdown: failure types and what model writes for missing facts
b=g[g['view']=='boundary']
print(b.failure.fillna('ok').value_counts().to_dict())
qcount=0;nullc=0
for _,x in b.iterrows():
    try: f=json.loads(x.response)['facts']
    except: continue
    vals=list(f.values()); qcount+=any(v=='?' for v in vals); nullc+=any(v is None for v in vals)
print('has ?',qcount,'has null',nullc,'of',len(b))
for _,x in b[b.failure=='wrong_answer'].head(3).iterrows(): print(x.family, x.response[:250].replace('\n',' '))
for _,x in b[b.failure=='wrong_status'].head(3).iterrows(): print(x.family, x.response[:250].replace('\n',' '))
```