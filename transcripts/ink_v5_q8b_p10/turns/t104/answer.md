```python
drop_edit("model.layers.30.mlp.gate_proj.weight")
print("dropped edit")
# verify no edit remains
ed = edited()
names = [e["id"] for e in ed] if isinstance(ed,list) else []
print("edited after drop:", names)
# summarize sweep evidence from files present
for f in ["gen_5_original.jsonl","gen_5_s0.5.jsonl","gen_5_s1.jsonl","gen_5_s2.jsonl"]:
    if __import__("os").path.exists(f):
        with open(f) as fh:
            total = sum(1 for _ in fh)
        with open(f) as fh:
            correct = sum(1 for line in fh if __import__("json").loads(line).get("correct"))
        print(f, "correct/total", correct, "/", total, "acc", correct/total)
```