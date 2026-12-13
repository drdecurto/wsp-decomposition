```python
# Inspect what went wrong in edited outputs
for s_ in ['0.5','2']:
    S=[json.loads(l) for l in open(f'gen_7_s{s_}.jsonl')]
    for g in S[:2]: print(s_, repr(g['response'][:350])); print('---')
```