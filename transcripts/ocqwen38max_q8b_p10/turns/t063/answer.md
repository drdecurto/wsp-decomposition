```python
# Hypothesis: tf4_labels contain both slash and non-slash (decimal/int) answer positions; inspect class balance and targets.
import json, collections, os
work = "$WSP_ROOT/wsp/runs/ocqwen38max_q8b_p10/work"
labels = json.load(open(work+"/tf4_labels.json"))
cnt = collections.Counter((l.get('class'), l.get('target')) for l in labels)
print(cnt)
# show examples per class
seen=set()
for l in labels:
    k=(l.get('class'),l.get('target'))
    if k not in seen:
        seen.add(k)
        print("\n", k, str(l)[:300])
```