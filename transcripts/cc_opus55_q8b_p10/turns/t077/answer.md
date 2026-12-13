The gate is clean: about 1.0 at missing-fact positions, 0.04 at present facts and about 0 at status positions. I'll test this L28 edit (N1) in isolation. I'll temporarily drop E2 from the edited set (best_1 keeps it) and sweep N1 alone on 128 fresh dev problems: 72 boundary not used in the probe, plus 56 from other views to watch for collateral damage to facts.

```python
# Save N1 alone (E2 kept in best_1) and build sweep set: 72 unused dev boundary + 56 other-view dev
for n in list(edited()): drop_edit(n)
save_edit('model.layers.28.mlp.down_proj.weight', N1)
print(edited())
used=set(d['id'] for d,_,_ in bsel); hold=set(split['hold'])
bfree=[d['id'] for d in bdev if d['id'] not in used]; random.shuffle(bfree)
oth=[d for d in P.values() if d['group_id'] in dev and d['view']!='boundary' and d['view']!='units']
random.shuffle(oth)
sw=bfree[:72]+[d['id'] for d in oth[:56]]
print(len(sw), collections.Counter(P[i]['view'] for i in sw))
json.dump(sw,open('sweep9.json','w'))
```