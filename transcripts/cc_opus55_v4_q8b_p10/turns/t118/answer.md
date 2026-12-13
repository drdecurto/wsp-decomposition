```python
# Attribute pass-9 gains: per family/view w2r, and fraction use in answers orig vs edited; save best_2
E={json.loads(l)['id']:json.loads(l) for l in open(f'{W}/gen_9_edited.jsonl')}
O={json.loads(l)['id']:json.loads(l) for l in open(f'{W}/gen_9_original.jsonl')}
rows=[]
for i in E:
    fe=bool(re.search(r'"answer"\s*:\s*\{[^}]*/',E[i]['response'])); fo=bool(re.search(r'"answer"\s*:\s*\{[^}]*/',O[i]['response']))
    rows.append(dict(id=i,fam=E[i]['family'],view=E[i]['view'],oc=O[i]['correct'],ec=E[i]['correct'],fo=fo,fe=fe,ofail=O[i]['failure']))
T=pd.DataFrame(rows)
print('frac use orig',T.fo.sum(),'edited',T.fe.sum())
w=T[(~T.oc)&T.ec]; print(w.groupby(['fam','view']).size().to_dict()); print(w.ofail.value_counts().to_dict(), 'frac in edited among w2r', w.fe.sum())
print(T.groupby('fam')[['oc','ec']].mean().round(3).to_dict())
shutil.copytree(_ED, f'{W}/best_2', dirs_exist_ok=True); print(os.listdir(f'{W}/best_2'))
```