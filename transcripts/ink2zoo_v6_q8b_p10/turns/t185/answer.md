```python
import os
print(os.path.abspath('runs/ink2zoo_v6_q8b_p10/work'))
print(os.path.isdir('runs/ink2zoo_v6_q8b_p10/work'))
print(os.getcwd())
for f in sorted(os.listdir('.')):
    print(f)
```