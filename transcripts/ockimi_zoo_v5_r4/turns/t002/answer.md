```python
# Locate the writable work directory under the task sandbox and inspect the zoo/data.
import os, json, glob, collections
print('cwd',os.getcwd())
print('cwd files',os.listdir('.')[:50])
print('ADAPTERS',ADAPTERS)
for a in ADAPTERS: print(a,ZOO_INFO[a])
print('stats',json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json')))
rows=[json.loads(x) for x in open('$WSP_ROOT/wsp/practice_v2/practice.jsonl')]
print('rows',len(rows),'keys',list(rows[0]))
print(json.dumps(rows[0],ensure_ascii=False)[:1800])
print('edited',edited())
WORK=os.path.abspath('runs/ockimi_zoo_v5_r4/work')
print('WORK',WORK,os.path.exists(WORK))
```