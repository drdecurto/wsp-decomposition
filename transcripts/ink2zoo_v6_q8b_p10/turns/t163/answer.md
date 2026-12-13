```python
import json
from collections import Counter, defaultdict
for tag in ['gen_1','gen_2_original']:
    lines=[json.loads(l) for l in open(tag+'.jsonl')]
    print('==',tag,'n=',len(lines))
    print('views', Counter(d['view'] for d in lines))
    print('langs', len(set(d['language'] for d in lines)), 'families', Counter(d['family'] for d in lines))
    print('acc overall', round(sum(d['correct'] for d in lines)/len(lines),4))
    byview=defaultdict(list)
    for d in lines: byview[d['view']].append(d['correct'])
    print('acc by view', {k:round(sum(v)/len(v),3) for k,v in byview.items()})
```