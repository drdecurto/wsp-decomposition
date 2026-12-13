```python
# Hypothesis: code 58-61 contain the latest sweeps/comparisons and explain current edited state/results.
import os
work="runs/ocqwen38max_zoo_q8b_p10/work"
for c in ["code_58.py","code_59.py","code_60.py","code_61.py"]:
    p=os.path.join(work,".kq",c)
    print("\n"+"="*20, c, "="*20)
    print(open(p).read())
```