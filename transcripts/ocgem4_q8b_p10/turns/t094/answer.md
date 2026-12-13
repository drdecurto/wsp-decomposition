```python
# Hypothesis: Understand what the model computes in `explanation` vs `answer` in gen_1, and what happens if the model writes `facts` -> `explanation` -> `status` -> `answer` vs `status` -> `answer` -> `facts` -> `explanation`.
# Let's inspect actual `explanation` texts from `gen_1` for each family (affine, rate, energy, mean, product, variance).
for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    items = [g for g in gen1 if practice_by_id[g['id']]['family'] == fam and practice_by_id[g['id']]['view'] == 'base']
    print(f"=== FAMILY: {fam} ===")
    for g in items[:2]:
        p = practice_by_id[g['id']]
        print("ID:", g['id'], "Correct:", g['correct'], "Failure:", g.get('failure_reason'))
        print("Gold:", json.dumps(p['gold_response'], ensure_ascii=False)[:250])
        print("Pred:", g['text'].replace('\n', ' ')[:280])
```