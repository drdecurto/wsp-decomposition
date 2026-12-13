```python
# Inspect work folder contents and a few practice rows
import json, os
print(open('sample_ids.json').read()[:2000])
print('edited:', os.listdir('edited'))
base = '$WSP_ROOT/wsp/practice_v2/practice.jsonl'
n=0
with open(base) as f:
    for line in f:
        r = json.loads(line)
        if n<2:
            print(json.dumps({k:(v if k!='prompt' else v) for k,v in r.items()}, ensure_ascii=False)[:1500])
            print('====')
        n+=1
print('rows', n)
```