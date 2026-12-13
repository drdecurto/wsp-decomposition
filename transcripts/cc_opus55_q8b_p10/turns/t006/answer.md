```python
# Hypothesis: read failures, esp. wrong_answer and why es/it/eu/lb are 0 (maybe facts/answer format, e.g. decimals instead of fractions).
g=[json.loads(l) for l in open(f'{W}/gen_1.jsonl')]
print(g[0].keys())
byid=df.set_index('id')
for x in g[:1]: print({k:(str(v)[:200]) for k,v in x.items()})
```