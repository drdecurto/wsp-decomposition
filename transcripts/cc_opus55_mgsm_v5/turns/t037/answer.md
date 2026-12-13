```python
# Understand tf3 design: show T columns, an example dec vs ctl text tail, and logprob stats of "Answer" token per lang/kind
print(T.columns.tolist())
tx=json.load(open('tf3_texts.json')); print(type(tx), len(tx))
i_ru=[i for i,x in enumerate(t3) if x[1]=='ru' and x[2]=='Answer']
for i in i_ru[:1]+[j for j in i_ru if t3[j][4]=='ctl'][:1]:
    s=tx[i] if isinstance(tx[i],str) else json.dumps(tx[i]); print(t3[i][4], repr(s[-250:]))
print(T.drop(columns=['id']).groupby(['lang','kind']).mean(numeric_only=True).round(2).head(30))
```