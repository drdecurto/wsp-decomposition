```python
# Inspect gen_1.jsonl and practice dataset to understand baseline performance and failure modes
import shutil
# Clean up the duplicate nested 'runs' directory if needed, or first inspect everything
print("In WORK:", os.listdir(WORK))
if os.path.exists("runs/ocgem4_q8b_p10/work"):
    for fn in os.listdir("runs/ocgem4_q8b_p10/work"):
        if not os.path.exists(fn):
            shutil.copy("runs/ocgem4_q8b_p10/work/" + fn, fn)

gen1 = [json.loads(line) for line in open("gen_1.jsonl")]
print("gen_1 count:", len(gen1))
print("gen_1 sample keys:", gen1[0].keys())
print("gen_1 first item (without full text):", {k: v for k, v in gen1[0].items() if k != 'text' and k != 'response'})
```