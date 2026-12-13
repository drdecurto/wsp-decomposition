```python
# Hypothesis: Analyze the exact failure mechanisms in gen_1.jsonl to see why wrong_answer=340, wrong_facts=64, wrong_status=30 happen.
gen1 = [json.loads(line) for line in open('gen_1.jsonl')]
print("Keys in gen1[0]:", gen1[0].keys())
print("Sample gen1[0]:", {k: v for k, v in gen1[0].items() if k != 'prompt'})

# Let's inspect failures by view, family, and what the response looks like
by_view_fail = defaultdict(Counter)
key_orders = Counter()
status_preds = defaultdict(Counter)
answer_types = Counter()

for g in gen1:
    r = rows[g['id']]
    v = r['view']
    gold = json.loads(r['gold_response'])
    by_view_fail[v][g.get('failure_reason', 'correct' if g['correct'] else 'unknown')] += 1
    try:
        pred = json.loads(g['text'])
        if isinstance(pred, dict):
            key_orders[tuple(pred.keys())] += 1
            status_preds[gold['status']][str(pred.get('status'))] += 1
    except Exception as e:
        key_orders[('INVALID_JSON',)] += 1

print("\nKey orders in predictions:")
for k, c in key_orders.most_common(10):
    print(f"  {k}: {c}")

print("\nGold status vs Pred status:")
for gs, cnts in status_preds.items():
    print(f"  Gold={gs}: {dict(cnts)}")

print("\nFailures by view:")
for v, cnts in sorted(by_view_fail.items()):
    print(f"  {v:18s}: {dict(cnts)}")
```