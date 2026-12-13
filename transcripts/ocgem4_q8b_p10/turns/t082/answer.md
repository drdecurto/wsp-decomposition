```python
# Hypothesis: Look at the group counts:
# 200 groups in practice + 12 test_groups_excluded (2 per family * 6 families = 12 test groups; 12 * 13 languages * 8 views = 1,248 test prompts)!
# So the 6 families in the benchmark are literally:
#   affine, energy, mean, product, rate, variance!
#
# Let's check what `diag_512_ids.json`, `val_512_ids.json`, and `splits.json` in our CWD contain!
with open("splits.json") as f:
    splits = json.load(f)
print("splits.json keys:", list(splits.keys()))
for k, v in splits.items():
    print(f"  {k}: {len(v)}")
```