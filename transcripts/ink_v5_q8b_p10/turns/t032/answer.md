```python
# Inspect current state and notes
import os, json, glob, sys
work = "$WSP_ROOT/users/ink_v5_q8b_p10/work"
print("work exists:", os.path.exists(work))
for f in sorted(glob.glob(os.path.join(work, "*.jsonl")))[:3]:
    print("file:", f, "size:", os.path.getsize(f))
# load a sample of practice data
practice_path = "$WSP_ROOT/wsp/practice_v2/practice.jsonl"
with open(practice_path) as f:
    for i in range(3):
        line = f.readline()
        obj = json.loads(line)
        print(obj["id"], obj["family"], obj["view"], obj["language"], obj["split"])
# list edited tensors from save files
edited_dir = os.path.join(work, "edited")
print("edited dir:", edited_dir, os.path.exists(edited_dir))
```

