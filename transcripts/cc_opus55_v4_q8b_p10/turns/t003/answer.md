```python
# cwd is the work dir
W='.'
print(edited())
P='$WSP_ROOT/wsp/practice_v2'
df=pd.read_json(P+'/practice.jsonl',lines=True)
print(df.split.value_counts().to_dict(), df.family.value_counts().to_dict(), df.view.value_counts().to_dict())
r=df.iloc[0]; print(json.dumps(r.prompt,ensure_ascii=False)[:1800]); print(r.gold_response[:600])
```