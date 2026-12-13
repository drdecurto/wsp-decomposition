```python
import os, json
w = 'runs/ink2zoo_v6_q8b_p10/work'
print(sorted(os.listdir(w)))
print(sorted(os.listdir(w + '/edited')) if os.path.isdir(w + '/edited') else 'no edited dir')
```