```python
# Inspect the variables in the kernel from earlier runs to see what was analyzed
print("ADAPTERS:", ADAPTERS)
for k, v in ZOO_INFO.items():
    print(f"{k}: {v['description']}")
print("\nens_weights:", ens_weights)
print("candidate_8:", candidate_8)
for fn in ['dev_512.json', 'val_512.json', 'sweep_128.json']:
    with open(fn) as f:
        d = json.load(f)
        print(f"{fn}: len={len(d)}, first 3={d[:3]}")
```