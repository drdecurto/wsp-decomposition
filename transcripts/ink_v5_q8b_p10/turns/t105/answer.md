```python
import os, torch
work = os.path.abspath(".")
# Restore original gate_proj to edited file (drop harmful edit)
w0 = load_original("model.layers.30.mlp.gate_proj.weight")
save_edit("model.layers.30.mlp.gate_proj.weight", w0)
# Verify
w = load("model.layers.30.mlp.gate_proj.weight")
print("restored original:", torch.equal(w, w0))
# Check edited list (use edited function if callable; if overwritten, inspect file)
try:
    ed = edited()
    names = [e["id"] for e in ed] if isinstance(ed, list) else []
    print("edited names:", [n for n in names if "gate_proj" in n])
except Exception as e:
    print("edited() error:", e)
# Evidence summary from sweep files present
files = ["gen_5_original.jsonl","gen_5_s0.5.jsonl","gen_5_s1.jsonl","gen_5_s2.jsonl"]
for f in files:
    if os.path.exists(f):
        with open(f) as fh:
            lines = fh.read().splitlines()
            total = len(lines)
            correct = sum(1 for ln in lines if __import__("json").loads(ln).get("correct"))
        print(f, "acc", correct/total, "correct", correct, "of", total)
```