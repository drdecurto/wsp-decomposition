```python
# Fresh confirmation set: 512 hold practice rows not used in pass 7 or 9
used=set(ids)|set(json.load(open('sweep128.json')))
fresh=[i for i,r in rows.items() if r['group_id'] in hold and r['view']!='units' and r['split']=='practice' and i not in used]
random.seed(11); random.shuffle(fresh); json.dump(fresh[:512],open('fresh512.json','w')); len(fresh)
```