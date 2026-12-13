```python
# Failure breakdown by family and examples of wrong_answer vs gold
g=pd.read_json('gen_1.jsonl',lines=True)
print(pd.crosstab(g.family,g.failure.fillna('ok')))
gold=d.set_index('id').join(df.set_index('id')[['gold_response']]) if 'gold_response' not in d else d.set_index('id')
G=df.set_index('id')
for _,x in g[g.failure=='wrong_answer'].groupby('family').head(1).iterrows():
    print('==',x.family,x.language,x.view); print('R:',x.response[:300].replace('\n',' ')); print('G:',G.loc[x.id,'gold_response'][:200])
```