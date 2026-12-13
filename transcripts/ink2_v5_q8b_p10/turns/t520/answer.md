```python
import os, json
wd = os.getcwd()
print(os.listdir(wd + '/fwd_2'))
print(os.listdir(wd + '/edited'))
print(json.load(open(wd + '/tf_items.json')) if os.path.getsize(wd + '/tf_items.json') < 20000 else 'big')
```