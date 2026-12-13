```python
# Hypothesis: parsing all generation files will reveal the trajectory of experiments and whether current edit improved accuracy.
import json, glob, os, collections, numpy as np, pandas as pd
work='$WSP_ROOT/wsp/runs/ocqwen38max_zoo_q8b_p10/work'
def summarize(path):
    correct=0; total=0; failures=collections.Counter(); by_view=collections.defaultdict(lambda:[0,0]); by_lang=collections.defaultdict(lambda:[0,0])
    ids=[]
    with open(path) as f:
        for line in f:
            d=json.loads(line); total+=1; ids.append(d['id'])
            if d.get('correct'): correct+=1
            elif d.get('failure'): failures[d['failure']]+=1
            v=d.get('view'); l=d.get('language')
            if v: by_view[v][1]+=1; by_view[v][0]+=int(bool(d.get('correct')))
            if l: by_lang[l][1]+=1; by_lang[l][0]+=int(bool(d.get('correct')))
    return {'path':os.path.basename(path),'n':total,'acc':correct/total if total else None,'failures':dict(failures),'ids_first':ids[:3], 'by_view':{k:f'{c}/{n}' for k,(c,n) in by_view.items()}}
summaries=[]
for p in sorted(glob.glob(work+'/gen_*.jsonl')):
    s=summarize(p); summaries.append(s)
df=pd.DataFrame([{k:v for k,v in s.items() if k not in ('by_view',)} for s in summaries])
print(df.to_string())
for s in summaries:
    if 'gen_6' in s['path'] or 'gen_8' in s['path'] or 'gen_1' in s['path']:
        print(s['path'], s['by_view'])
```