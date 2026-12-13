```python
# Check existing edits and dataset composition
print(os.listdir('edited'), edited())
print(df.groupby(['split','family']).size())
print(df.language.value_counts().to_dict())
for v in ['boundary','units','counterfactual']:
    r=df[df.view==v].iloc[0]; print(v, r.prompt[1]['content'][:300]); print(r.gold_response)
```