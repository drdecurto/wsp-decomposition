```python
# Check keys of gen1[0] and inspect base view examples across families
print("gen1 keys:", gen1[0].keys())
for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    items = [g for g in gen1 if practice_by_id[g['id']]['family'] == fam and practice_by_id[g['id']]['view'] == 'base' and practice_by_id[g['id']]['language'] == 'en']
    print(f"=== FAMILY: {fam} ===")
    for g in items[:2]:
        p = practice_by_id[g['id']]
        print("ID:", g['id'], "Correct:", g['correct'], "Failures:", [k for k in g if k.startswith('wrong_') or k.startswith('invalid') or k.startswith('cut') if g[k]])
        print("Gold:", p['gold_response'][:250])
        print("Pred:", g['response'].replace('\n', ' ')[:280])
```