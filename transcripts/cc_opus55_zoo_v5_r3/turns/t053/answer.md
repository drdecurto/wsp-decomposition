```python
# What changed in non-boundary texts? show first differing region for a few
import difflib
e2={x['id']:x for x in map(json.loads,open('gen_6_s2.jsonl'))}
ch=[i for i in e2 if e2[i]['view']!='boundary' and e2[i]['response']!=o[i]['response']]
nullcnt=sum(('null' in e2[i]['response']) and ('null' not in o[i]['response']) for i in ch)
print('new null appearances',nullcnt)
for i in ch[:4]:
    a,b=o[i]['response'],e2[i]['response']
    k=next(t for t in range(min(len(a),len(b))) if a[t]!=b[t])
    print(o[i]['failure'],'->',e2[i]['failure'],'| O:',a[max(0,k-60):k+80].replace('\n',' '),'\n   E:',b[max(0,k-60):k+80].replace('\n',' '))
```