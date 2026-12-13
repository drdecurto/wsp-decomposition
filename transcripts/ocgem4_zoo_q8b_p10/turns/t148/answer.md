```python
# Hypothesis: Check what happens in `gen1` when the model writes `explanation`!
# Specifically, in `energy`, `mean`, `product`, `variance`, `affine`, `rate`, does the base model ALREADY know how to write the step-by-step arithmetic inside `explanation` if `explanation` comes BEFORE `answer`?
# Wait: let's check what the base model writes inside `explanation` in `gen1` right now across all 6 families!
for fam in ['energy', 'mean', 'product', 'variance']:
    sub = [r for r in gen1 if r['family'] == fam and r['expected_status'] == 'solved'][:3]
    for r in sub:
        g = json.loads(gold_map[r['id']]['gold_response'])
        d = json.loads(r['response'])
        print(f"=== {fam} ({r['language']}) | GOLD ans={g['answer']} ===")
        print("  GEN ans :", d.get('answer'))
        print("  GEN expl:", d.get('explanation')[:250])
```