```python
# Hypothesis: strength 2.5 is the sweet spot (+2.9pp on dev, low invalid); rescale saved edit to 2.5 and prepare held-out confirm set.
import json, os

# current saved edit is strength 1 average; scale delta by 2.5
for name in edited():
    orig = load_original(name)
    cur = load(name)
    delta = cur - orig
    new = orig + 2.5 * delta
    save_edit(name, new)
    print(f"{name}: delta norm now {float((new-orig).norm()):.4f} rel {float((new-orig).norm()/orig.norm()):.6f}")

confirm = json.load(open("confirm_ids.json"))
sweep = set(json.load(open("sweep_ids_dev.json")))
print("\nconfirm ids:", len(confirm), "overlap with sweep:", len(set(confirm) & sweep))

# ensure <=512 and write confirm file (already json list; tool may accept path directly)
with open("confirm_ids_file.json", "w") as f:
    json.dump(confirm, f)
print("written confirm_ids_file.json")
```