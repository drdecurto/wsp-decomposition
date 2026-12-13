```python
# Inspect edited failures: invalid_json, wrong_schema, cut
E=[json.loads(l) for l in open('gen_7_edited.jsonl')]
print(E[0].keys())
fk=[k for k in E[0] if 'fail' in k or 'grade' in k or 'reason' in k]; print(fk, E[0].get(fk[0]) if fk else None)
```