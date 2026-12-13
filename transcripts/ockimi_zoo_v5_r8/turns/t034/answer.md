```python
# Reconstruct every generation/sweep outcome, paired transitions, and failure mix to establish exactly what has and has not been tested.
import pandas as pd, collections, math

def readj(f):
    return [json.loads(x) for x in open(f) if x.strip()]
def summ(f):
    r=readj(f); n=len(r)
    # inspect schema on first call
    ok=np.array([bool(x.get('correct',x.get('ok',False))) for x in r])
    fail=collections.Counter()
    for x in r:
        for k,v in x.get('failures',{}).items():
            if v: fail[k]+=1
        if 'failure' in x and x['failure']: fail[x['failure']]+=1
    return n, ok.mean() if n else None, fail
print('schema', readj('gen_7_original.jsonl')[0].keys())
print(json.dumps(readj('gen_7_original.jsonl')[0],ensure_ascii=False)[:1200])
for k in range(1,8):
    for f in sorted(glob.glob(f'gen_{k}*.jsonl')):
        r=readj(f); n,acc,fail=summ(f)
        print(os.path.basename(f),n,round(100*acc,2) if acc is not None else None,dict(fail))
print('dev/conf',len(json.load(open('dev512.json'))),len(json.load(open('conf512.json'))))
print('dev sample',str(json.load(open('dev512.json')))[:300])
```