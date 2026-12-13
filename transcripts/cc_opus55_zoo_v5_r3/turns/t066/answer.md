```python
# Build a 128-problem sweep set (hold groups: 64 boundary, 64 other views) for dose-response
hold=set(split['hold'])
hb=[i for i,r in rows.items() if r['group_id'] in hold and r['view']=='boundary']
ho=[i for i,r in rows.items() if r['group_id'] in hold and r['view'] not in ('boundary','units') and r['split']=='practice']
random.seed(7); random.shuffle(hb); random.shuffle(ho)
json.dump(hb[:64]+ho[:64],open('sweep128.json','w')); len(hb),len(ho)
```