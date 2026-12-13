```python
# Redo split robustly (shuffle a Python list) and check family balance
g=list(P.group_id.unique()); random.Random(0).shuffle(g)
A=set(g[:len(g)//2]); B=set(g[len(g)//2:])
print(len(A&B), P[P.group_id.isin(A)].family.value_counts().to_dict(), P[P.group_id.isin(B)].family.value_counts().to_dict())
json.dump({'A':list(A),'B':list(B)},open('split.json','w'))
PA=P[P.group_id.isin(A)&(P.view!='units')]
S=PA.groupby(['language','view'],group_keys=False).apply(lambda d:d.sample(5,random_state=1))
S=S.sample(512,random_state=2)
print(len(S), S.family.value_counts().to_dict(), S.view.value_counts().to_dict())
json.dump(list(S.id),open('diag1.json','w'))
```