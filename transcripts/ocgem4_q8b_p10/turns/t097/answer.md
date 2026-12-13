```python
# Hypothesis: When `answer` is emitted FIRST (`status` -> `answer` -> `facts` -> `explanation`), the `explanation` is conditioned on the WRONG `answer` already emitted!
# Let's see what the `explanation` actually says in energy, mean, product, rate, affine when `answer` is wrong!
for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    items = [g for g in gen1 if g['family'] == fam and not g['correct'] and g['language'] == 'en']
    print(f"=== {fam} (wrong en examples) ===")
    for g in items[:2]:
        p = practice_by_id[g['id']]
        print("View:", g['view'], "Failure:", g['failure'])
        print("Gold ans:", json.loads(p['gold_response'])['answer'], "Gold facts:", json.loads(p['gold_response'])['facts'])
        print("Resp:", g['response'].replace('\n', ' ')[:300])
        print("Resp end:", g['response'].replace('\n', ' ')[-250:])
```