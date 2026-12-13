```python
# paired sw flips and failure categories per language
eo={r['id']:r for r in o}; ee={r['id']:r for r in e}
ids=[i for i in eo if i in ee]
import collections
for L in ['sw','te','bn','ru']:
    s=[i for i in ids if eo[i]['language']==L]
    w2r=[i for i in s if not eo[i]['correct'] and ee[i]['correct']]
    r2w=[i for i in s if eo[i]['correct'] and not ee[i]['correct']]
    print(L,len(s),'w2r',len(w2r),'r2w',len(r2w),collections.Counter(ee[i]['failure'] for i in s), collections.Counter(eo[i]['failure'] for i in s))
sw_r2w=[i for i in ids if eo[i]['language']=='sw' and eo[i]['correct'] and not ee[i]['correct']]
for i in sw_r2w[:5]:
    print(i, ee[i]['failure'], '| O:', eo[i]['response'][-150:].replace('\n',' / '), '| E:', ee[i]['response'][-150:].replace('\n',' / '))
```