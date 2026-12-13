```python
# Hypothesis: Look at what happened in runs 1 to 114 by inspecting how df_comp, df_r1, dev_512.json, val_512.json, sweep_128.json were constructed, and what the last code cell (run 114) was investigating.
with open("dev_512.json") as f:
    dev_512 = json.load(f)
with open("val_512.json") as f:
    val_512 = json.load(f)
with open("sweep_128.json") as f:
    sweep_128 = json.load(f)

print("dev_512 len:", len(dev_512), "val_512 len:", len(val_512), "sweep_128 len:", len(sweep_128))
print("gen1 ids == dev_512?", [r['id'] for r in gen1] == dev_512)
```