```python
# Edit E2: ablate the three '?'-writing neurons (down_proj columns) L30 n10611, L31 n7425, L35 n7402; drop old edit; build sweep set
for n in edited(): drop_edit(n)
NEUR=[(30,10611),(31,7425),(35,7402)]
for l,j in NEUR:
    nm=f'model.layers.{l}.mlp.down_proj.weight'; w=load_original(nm).clone(); w[:,j]=0; save_edit(nm,w)
print(edited())
G=json.load(open('groups.json')); print({k:len(v) for k,v in G.items()})
dev=set(G['dev']); hold=set(G['hold'])
used=set(json.load(open('diag1.json')))|set(json.load(open('sweep128.json')))
prac=[r for r in P.values() if r['split']=='practice' and r['group_id'] in dev and r['id'] not in used]
random.seed(5); random.shuffle(prac)
bnd=[r['id'] for r in prac if r['view']=='boundary'][:64]; oth=[r['id'] for r in prac if r['view']!='boundary'][:64]
json.dump(bnd+oth,open('sweep_e2.json','w')); print(len(bnd),len(oth))
```