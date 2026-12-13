```python
# Prepare pass 6: 16 plain-prompt texts + explanation-first completions (from gen_2), pool 'all', to see where a first-key-selective key in MLP space fires across positions
g2=rd('gen_2.jsonl'); print(len(g2), g2[0].keys())
good=[r for r in g2 if r['correct'] and r['response'].lstrip().startswith('{\n  "explanation"')]
print(len(good))
idx_by_id={}
# map practice id -> derive text index via prompts order in tf3? use diag1 order
diag=json.load(open('diag1.json')); print(type(diag), (list(diag.keys()) if isinstance(diag,dict) else len(diag)))
```