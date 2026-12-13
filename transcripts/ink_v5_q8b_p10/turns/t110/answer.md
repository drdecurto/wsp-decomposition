```python
import os, json
print("FINAL SUBMISSION STATE")
print("edited dir:", os.listdir("./edited"))
# summarize sweep evidence from existing files
for f in ["gen_5_original.jsonl","gen_5_s0.5.jsonl","gen_5_s1.jsonl","gen_5_s2.jsonl"]:
    if os.path.exists(f):
        with open(f) as fh:
            lines = fh.read().splitlines()
        correct = sum(1 for ln in lines if json.loads(ln).get("correct"))
        print(f, correct, "/", len(lines), "acc", correct/len(lines))
print("EDIT REMOVED; ORIGINAL QWEN3-8B SUBMITTED")
```