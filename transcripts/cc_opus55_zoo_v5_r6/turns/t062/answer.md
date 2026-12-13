```python
# Build confirm set: 384 hold-practice rows (boundary oversampled) + 128 transfer_check rows; none used before
random.seed(7)
hold=set(G['hold'])
hp=[r for r in rows if r['split']=='practice' and r['group_id'] in hold and r['id'] not in used]
tc=[r for r in rows if r['split']=='transfer_check' and r['id'] not in used]
byv=collections.defaultdict(list)
for r in hp: byv[r['view']].append(r)
sel=[]
for v,L in byv.items():
    random.shuffle(L); sel+=L[:(96 if v=='boundary' else 41)]
sel=sel[:384]
random.shuffle(tc); tcb=[r for r in tc if r['view']=='boundary'][:32]; tco=[r for r in tc if r['view']!='boundary'][:96]
sel+=tcb+tco
ids=[r['id'] for r in sel]; json.dump(ids,open('confirm8.json','w'))
print(len(ids), collections.Counter(r['view'] for r in sel), collections.Counter(r['split'] for r in sel))
```