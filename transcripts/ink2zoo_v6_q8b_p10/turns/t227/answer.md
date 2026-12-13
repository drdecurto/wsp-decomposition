```python
# Reconstruct what gen_2 sweep compared: read gen_2_original meta vs sweep ids overlap
import json
sweep_ids = set(json.load(open('sweep_ids.json')))
gen1 = [json.loads(l) for l in open('gen_1.jsonl')]
print('gen_1 ids in sweep set:', sum(1 for r in gen1 if r['id'] in sweep_ids), '/', len(gen1))
# check gold correctness by view for sweep subset
sweep_rows = [r for r in gen1 if r['id'] in sweep_ids]
print('sweep subset acc on gen1 (orig?):', sum(r['correct'] for r in sweep_rows)/len(sweep_rows))
```