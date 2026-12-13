```python
import json
ids=json.load(open('sample_ids.json'))
print(type(ids), len(ids) if hasattr(ids,'__len__') else '')
tf=json.load(open('tf_items.json'))
print(len(tf))
# overlap between 150/151 tf items and gen rows
genids={r['id'] for r in [json.loads(l) for l in open('gen_1.jsonl')]}
tfids={t['id'] for t in tf}
print(len(genids & tfids), len(tfids - genids))
```