```python
# Check group_id overlap between dev_512, val_512, sweep_128, and inspect a couple of practice examples
dev_ids = json.load(open('dev_512.json'))
val_ids = json.load(open('val_512.json'))
swp_ids = json.load(open('sweep_128.json'))

dev_g = set(rows[i]['group_id'] for i in dev_ids)
val_g = set(rows[i]['group_id'] for i in val_ids)
swp_g = set(rows[i]['group_id'] for i in swp_ids)
print("Overlap dev & val groups:", len(dev_g & val_g))
print("Overlap dev & swp groups:", len(dev_g & swp_g))
print("Overlap val & swp groups:", len(val_g & swp_g))
print("Overlap dev & swp ids:", len(set(dev_ids) & set(swp_ids)))

ex = rows[dev_ids[0]]
print("\nSample prompt:", json.dumps(ex['prompt'], ensure_ascii=False)[:600])
print("Sample gold:", json.dumps(ex['gold_response'], ensure_ascii=False)[:400])
for v in ['boundary', 'counterfactual', 'distractor']:
    ex_v = next(r for r in rows.values() if r['view'] == v and r['language'] == 'en')
    print(f"\nSample {v} (en) user:", ex_v['prompt'][1]['content'][:300])
    print(f"Sample {v} (en) gold:", ex_v['gold_response'][:300])
```