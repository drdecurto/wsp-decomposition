```python
# Check tf4 label examples for each class, especially prefix tails, to know what decision positions are.
import json, os, collections
work="$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels=json.load(open(os.path.join(work,"tf4_labels.json")))
for c in ['slash','int_quote','null','fact_quote']:
    rows=[l for l in labels if l['class']==c]
    print("\nCLASS",c,len(rows))
    for r in rows[:4]:
        print({k:r.get(k) for k in ['family','view','language','target','prefix_tail']})
```