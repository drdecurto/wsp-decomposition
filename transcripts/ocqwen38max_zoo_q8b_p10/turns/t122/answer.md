```python
# Hypothesis: generation JSONL files contain enough to reconstruct accuracies and failure modes for previous sweeps.
import json, os, collections, itertools
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
def head(path, n=2):
    with open(path) as f:
        lines=[]
        for i,l in enumerate(f):
            if i>=n: break
            lines.append(l[:1000])
    return lines
for p in ['gen_1.jsonl','gen_6_original.jsonl','gen_6_edited.jsonl']:
    print('###',p)
    print(head(work+'/'+p))
```