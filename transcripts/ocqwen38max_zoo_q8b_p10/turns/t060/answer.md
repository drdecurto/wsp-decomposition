```python
# The forward pass changed cwd; restore wsp root so load()/save_edit relative paths work, then rescale edits to 2.5.
import os, json
os.chdir("$WSP_ROOT/wsp")
print("cwd:", os.getcwd())

print("edited tensors:", edited())
for name in edited():
    orig = load_original(name)
    cur = load(name)
    delta = cur - orig
    new = orig + 2.5 * delta
    save_edit(name, new)
    print(f"{name}: delta norm {float((new-orig).norm()):.4f} rel {float((new-orig).norm()/orig.norm()):.6f}")

confirm = json.load(open("runs/ocqwen38max_zoo_q8b_p10/work/confirm_ids.json"))
print("\nconfirm ids:", len(confirm))
with open("runs/ocqwen38max_zoo_q8b_p10/work/confirm_ids_file.json", "w") as f:
    json.dump(confirm, f)
print("written")
```