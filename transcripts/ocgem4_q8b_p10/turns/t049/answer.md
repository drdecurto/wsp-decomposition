```python
# Inspect the remaining boundary failures and all families in practice dataset
with open(os.path.join(PRACTICE, "stats.json")) as f:
    stats = json.load(f)
print("Practice stats:", json.dumps(stats, indent=2)[:2000])

# Also inspect boundary wrong_facts cases
print("\n=== Boundary wrong_facts examples ===")
for x in [x for x in gen1 if x['failure'] == 'wrong_facts' and x['view'] == 'boundary'][:10]:
    p = practice_by_id[x['id']]
    gold_obj = json.loads(p['gold_response'])
    pred_obj = json.loads(x['response'])
    print(f"[{x['family']}|{x['language']}] USER: {p['prompt'][1]['content'][:140]}")
    print(f"  GOLD status: {gold_obj['status']} | facts: {gold_obj['facts']}")
    print(f"  PRED status: {pred_obj.get('status')} | facts: {pred_obj.get('facts')}")
```