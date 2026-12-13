```python
# Inspect zoo adapter descriptions to pick the most relevant subset for the exact-rational answer style.
import sys, json
sys.path.insert(0, '$WSP_ROOT/wsp/zoo8b')
import zoo
for a, info in zoo.ZOO_INFO.items():
    print(a, '=>', info.get('description', ''))
```