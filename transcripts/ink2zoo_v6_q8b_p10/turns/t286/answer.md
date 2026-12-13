```python
import os, json
work = os.getcwd()
print("edited dir:", os.listdir(os.path.join(work, "edited")))
# check the sweep files' grading: do they contain grades?
with open(os.path.join(work, "gen_2_original.jsonl")) as f:
    d = json.loads(f.readline())
print(json.dumps(d, indent=1)[:2000])
```