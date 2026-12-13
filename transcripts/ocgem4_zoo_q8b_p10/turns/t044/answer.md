```python
# Hypothesis: Inspect specific examples of wrong_answer and wrong_facts across families to see why the original model fails.
for fam in ['mean', 'energy', 'product', 'variance', 'rate', 'affine']:
    ex_fail = [g for g in gen1 if g['family'] == fam and not g['correct']][:2]
    print(f"=== FAMILY: {fam} ===")
    for g in ex_fail:
        r = rows[g['id']]
        print(f"  View={g['view']}, Fail={g['failure']}")
        print(f"  User: {r['prompt'][1]['content'][:200]}")
        print(f"  Gold: {r['gold_response'][:250]}")
        print(f"  Pred: {g['response'].replace(chr(10), ' ')[:250]}")
```
