```python
# Hypothesis: archived dose-response outputs can distinguish whether unit strength is the best-supported conservative choice or whether halving/dropping it is safer.
import os, glob, json
for p in sorted(glob.glob(work+'/gen_*.jsonl')):
    try:
        rows=[json.loads(x) for x in open(p)]
        print(os.path.basename(p),len(rows),'correct',sum(r['correct'] for r in rows),'failures',dict(__import__('collections').Counter(r['failure'] for r in rows)))
    except Exception as e: print(p,e)
print('\nforward dirs', [os.path.basename(x) for x in glob.glob(work+'/fwd_*')])
```