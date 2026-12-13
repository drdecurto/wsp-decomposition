```python
# Audit the last paired validation before deciding whether the failed-confirmation edit should be retained or reverted.
import json, math
from pathlib import Path
from collections import Counter
work=Path('$WSP_ROOT/wsp/runs/ockimi_zoo_v5_r7/work')
o={x['id']:x for x in map(json.loads,open(work/'gen_10_original.jsonl'))}
e={x['id']:x for x in map(json.loads,open(work/'gen_10_edited.jsonl'))}
ids=list(o)
print('Changed correctness cases:')
for i in ids:
    if o[i]['correct']!=e[i]['correct']:
        print(i,o[i]['family'],o[i]['language'],o[i]['view'],'orig',o[i]['correct'],o[i]['failure'],'edit',e[i]['correct'],e[i]['failure'])
        print(' O:',o[i]['response'][-220:].replace('\n',' '))
        print(' E:',e[i]['response'][-220:].replace('\n',' '))
for label,subset in [('all',ids),('test_views',[i for i in ids if o[i]['view']!='units'])]:
    wr=sum(not o[i]['correct'] and e[i]['correct'] for i in subset)
    rw=sum(o[i]['correct'] and not e[i]['correct'] for i in subset)
    print(label,'n',len(subset),'original',sum(o[i]['correct'] for i in subset)/len(subset),'edited',sum(e[i]['correct'] for i in subset)/len(subset),'diff',(wr-rw)/len(subset),'wr/rw',wr,rw)
print('\nAll changed failure categories:')
c=Counter((o[i]['failure'] or 'ok',e[i]['failure'] or 'ok') for i in ids if o[i]['failure']!=e[i]['failure'])
print(c)
print('\nPer-family paired delta:')
for f in sorted({o[i]['family'] for i in ids}):
    ss=[i for i in ids if o[i]['family']==f]
    print(f,len(ss),sum(o[i]['correct'] for i in ss),sum(e[i]['correct'] for i in ss))
```