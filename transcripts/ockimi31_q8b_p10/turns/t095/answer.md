```python
# Read generation records directly to establish which prior mechanisms helped or harmed.
import inspect
print('loadgen',inspect.getsource(loadgen)); print('summ',inspect.getsource(summ))
def readgen(path):
    return [json.loads(l) for l in open(path)]
for fn in ['gen_1.jsonl']+[f'gen_4_s{x}.jsonl' for x in ['-1','0.5','1','2','4']]+[f'gen_5_s{x}.jsonl' for x in ['0.25','0.5','1','2']]+[f'gen_8_s{x}.jsonl' for x in ['-1','0.5','1','2','4']]:
    rr=readgen(fn)
    print('\n',fn,'n',len(rr),'keys',list(rr[0]))
    print('correct',sum(bool(r.get('correct')) for r in rr),'grade counts',collections.Counter(str(r.get('grade'))[:50] for r in rr).most_common(3))
    print('sample',str(rr[0])[:300])
```