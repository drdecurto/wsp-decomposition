```python
# Replace old (ineffective) zoo edit with the rank-1 null-detector edit; prepare sweep problem set from HOLD groups
for n in list(edited()): drop_edit(n)
for l in E: save_edit(f'model.layers.{l}.mlp.down_proj.weight', E[l])
print(edited())
hold=set(sp['hold']); random.seed(1)
hb=[r['id'] for r in rows if r['split']=='practice' and r['group_id'] in hold and r['view']=='boundary']
ho=[r['id'] for r in rows if r['split']=='practice' and r['group_id'] in hold and r['view'] not in ('boundary','units')]
random.shuffle(hb); random.shuffle(ho)
sw=hb[:80]+ho[:48]; json.dump(sw,open('sweep6.json','w'))
with open('notes.md','a') as f: f.write("""
- (restart) old edit = zoo mean delta on L30/35 o_proj + L34/35 MLP: sweep pass4 no gain (s1 8.6% vs orig 9.4%, s4 breaks JSON). DROPPED.
- Finding: boundary rows: missing fact written as "?" (token ' "?' id %d) instead of null (' null' 845): 33/46 null slots in pass1. System msg says 'Missing fields are shown as ?', user says 'Missing facts: null'.
- Pass5 TF (tf5_texts/meta): at '"key":' position miss: lp("?)=-0.8, lp(null)=-9.9. MLP DLA miss-specific: L30 +2.6, L34 +2.25. Detector neurons: L27 n8966 (miss act 13.1, pres 0.09), L32 n2609 (11.2 vs -1.4).
- Edit B: down_proj cols L27[:,8966], L32[:,2609] += beta*unit(gamma*(U[null]-U["?])), beta 2.54/2.98 (pred +13 nats on miss, ~0 on present). Rank-1 each.
"""%Q)
len(sw)
```