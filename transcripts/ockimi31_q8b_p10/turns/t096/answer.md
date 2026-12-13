```python
# Summarize all saved generation outcomes without relying on lost helper functions.
def readgen(path):
    return [json.loads(l) for l in open(path)]
files=['gen_1.jsonl']+[f'gen_4_s{x}.jsonl' for x in ['-1','0.5','1','2','4']]+[f'gen_5_s{x}.jsonl' for x in ['0.25','0.5','1','2']]+[f'gen_8_s{x}.jsonl' for x in ['-1','0.5','1','2','4']]
for fn in files:
    rr=readgen(fn)
    print('\n',fn,'n',len(rr),'keys',list(rr[0]))
    for key in ['correct','is_correct','ok']:
        if key in rr[0]: print(key,sum(bool(r.get(key)) for r in rr))
    print('grade',collections.Counter(str(r.get('grade'))[:70] for r in rr).most_common(4))
    if fn=='gen_1.jsonl': print('sample',str(rr[0])[:500])
```