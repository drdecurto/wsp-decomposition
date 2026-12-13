```python
# Summarize sweep passes 4 and 7 (which strengths helped) + gen_5
import pandas as pd
def acc(f):
    R=[json.loads(l) for l in open(f)]
    k=[k for k in R[0] if 'correct' in k or 'grade' in k]
    return len(R), R[0].keys() if not k else k
print(acc('gen_7_s1.jsonl'))
```