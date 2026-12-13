```python
import os, json
wd = os.getcwd()
aa = json.load(open(wd + '/answer_analysis.json'))
print(json.dumps(aa, indent=1)[:6000])
```