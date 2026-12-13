```python
# Hypothesis: the saved generation outputs and notes will reveal whether the current MLP edit has credible evidence for a focused final test.
import os, json, glob
w="runs/ocgpt6luna_q8b_p10/work"
print("cwd", os.getcwd(), "work exists", os.path.isdir(w))
print("files", sorted(os.listdir(w))[:80])
p=os.path.join(w,"notes.md")
print("notes:", open(p).read()[-4000:] if os.path.exists(p) else "(missing)")
for f in sorted(glob.glob(w+"/gen_*.jsonl")):
    print("\n",os.path.basename(f),os.path.getsize(f))
    with open(f) as h:
        for line in list(h)[:2]:
            d=json.loads(line)
            print({k:(str(v)[:220] if k in ("text","completion","response","prompt") else v) for k,v in d.items() if k in ("id","grade","correct","text","completion","response","status","failure")})
```