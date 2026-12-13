```python
# hypothesis: there remain groups outside dev1 ∪ sw_ids; use them (all rows) for held9
def gset(f): return {byid[i]['group_id'] for i in json.load(open(f)) if isinstance(i,str) and i in byid}
d1=gset('dev1.json'); sw=gset('sw_ids.json'); p3=gset('p3_ids.json')
allg={r['group_id'] for r in rows if r['split']=='practice'}
free=allg-d1-sw
print(len(d1&sw), len(free), len(free-p3))
```