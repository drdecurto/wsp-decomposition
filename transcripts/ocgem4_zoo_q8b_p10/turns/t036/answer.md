```python
# Check dev_512.json, val_512.json, sweep_128.json properties (views, languages, group_ids)
rows = {}
with open(f"{PRACTICE}/practice.jsonl") as f:
    for line in f:
        r = json.loads(line)
        rows[r['id']] = r

for fn in ['dev_512.json', 'val_512.json', 'sweep_128.json']:
    with open(fn) as f:
        ids = json.load(f)
    views = Counter(rows[i]['view'] for i in ids)
    langs = Counter(rows[i]['language'] for i in ids)
    gids = set(rows[i]['group_id'] for i in ids)
    fams = Counter(rows[i]['family'] for i in ids)
    print(f"=== {fn} (n={len(ids)}, groups={len(gids)}) ===")
    print("  views:", dict(views))
    print("  langs:", dict(langs))
    print("  fams:", dict(fams))
```