```python
# Save E2 at overall strength 1.5 and build held-out 512 set (hold groups, stratified over view/lang)
sp=json.load(open(f'{W}/split.json')); hold_g=set(sp['hold'])
H_rows=[r for r in rows if r['group_id'] in hold_g]
random.seed(7); random.shuffle(H_rows)
# stratify by view: 64 each
byv=collections.defaultdict(list)
for r in H_rows: byv[r['view']].append(r['id'])
hold512=[i for v in byv for i in byv[v][:64]]
print(len(H_rows),len(hold512),collections.Counter(BY[i]['family'] for i in hold512).most_common())
json.dump(hold512,open(f'{W}/hold512.json','w'))
a=1.5
save_edit('model.layers.16.mlp.down_proj.weight',Wo+(2*a)*E1)
for L in [20,24]:
    nm=f'model.layers.{L}.mlp.down_proj.weight'; save_edit(nm,load_original(nm)+a*E2[L])
edited()
```