```python
# held-out confirmation set: hold groups, practice split, 192 boundary + 320 other views
hp=[r for r in P.values() if r['split']=='practice' and r['group_id'] in hold]
random.seed(11); random.shuffle(hp)
hb=[r['id'] for r in hp if r['view']=='boundary'][:192]; ho=[r['id'] for r in hp if r['view']!='boundary'][:320]
json.dump(hb+ho,open('hold512.json','w')); print(len(hb),len(ho), collections.Counter(P[i]['family'] for i in hb).most_common(5))
```