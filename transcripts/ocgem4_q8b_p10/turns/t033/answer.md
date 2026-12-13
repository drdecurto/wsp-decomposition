```python
# Inspect splits.json, diag_512_ids.json, val_512_ids.json and practice stats
with open(os.path.join(work_dir, "splits.json")) as f:
    splits = json.load(f)
with open(os.path.join(work_dir, "diag_512_ids.json")) as f:
    diag_ids = json.load(f)
with open(os.path.join(work_dir, "val_512_ids.json")) as f:
    val_ids = json.load(f)

print("splits keys:", splits.keys(), {k: len(v) for k, v in splits.items() if isinstance(v, list)})
print("diag_ids len:", len(diag_ids), "first 3:", diag_ids[:3])
print("val_ids len:", len(val_ids), "first 3:", val_ids[:3])
```