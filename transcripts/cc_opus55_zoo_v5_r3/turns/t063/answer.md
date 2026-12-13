```python
# How many boundary failures still write "?" for missing facts (could stronger edit help?) and build transfer_check file
q=sum('"?"' in e['response'] for e in bf); print('still ? in failing boundary:',q, 'of',len(bf))
import random
random.seed(1)
tc=[i for i,r in rows.items() if r['split']=='transfer_check' and r['view']!='units']
random.shuffle(tc); json.dump(tc[:512],open('tc512.json','w'))
print(collections.Counter(rows[i]['view'] for i in tc[:512]))
```