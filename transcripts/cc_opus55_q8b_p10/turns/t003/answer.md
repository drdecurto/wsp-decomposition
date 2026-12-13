```python
# Hypothesis: check boundary/other view golds to know expected behaviour; then build stratified diagnostic set.
for v in ['boundary','distractor','expansion','counterfactual']:
    r=df[(df.family=='rate')&(df.language=='en')&(df.view==v)].iloc[0]
    print('==',v, r.prompt[1]['content'][:350].replace('\n',' | ')); print('  GOLD',r.gold_response[:250])
print(df[df.view=='boundary'].gold_response.str.extract(r'"status":"(\w+)"')[0].value_counts())
print(df[df.view!='boundary'].gold_response.str.extract(r'"status":"(\w+)"')[0].value_counts())
print(df.groupby('family').group_id.nunique())
```