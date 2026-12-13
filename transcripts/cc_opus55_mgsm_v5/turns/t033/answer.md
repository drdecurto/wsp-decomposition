```python
# Inspect work folder contents, notes, and previous pass summaries
W=WORK if isinstance(WORK,str) else str(WORK)
print(W, sorted(os.listdir('.')))
print(open('notes.md').read()[-3000:])
for f in sorted(glob.glob('gen_*.jsonl')):
    rr=[json.loads(l) for l in open(f)]
    print(f, len(rr), list(rr[0].keys()))
print(ZOO if not hasattr(ZOO,'__len__') or len(str(ZOO))<1500 else str(ZOO)[:1500])
```