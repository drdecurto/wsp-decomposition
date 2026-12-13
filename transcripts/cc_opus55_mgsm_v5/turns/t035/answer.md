```python
# Check ru no_answer_line last lines, tf3 kinds, and how the 3 neuron columns were changed (scale factor?)
for r in g1[(g1.language=='ru')&(g1.failure=='no_answer_line')].response.head(4):
    print(repr(r.strip().splitlines()[-1][:120]))
t3=json.load(open('tf3_meta.json')); print(collections.Counter((x[2],x[4]) for x in t3).most_common(10))
t1=json.load(open('tf1_meta.json')); print(collections.Counter(x[2] for x in t1))
for n,c in [('model.layers.31.mlp.down_proj.weight',10023),('model.layers.34.mlp.down_proj.weight',228),('model.layers.35.mlp.down_proj.weight',3300)]:
    o=load_original(n)[:,c]; e=load(n)[:,c]
    print(n,c,'orig norm',o.norm().item(),'new norm',e.norm().item(),'cos',torch.cosine_similarity(o,e,0).item(), 'ratio', (e@o/(o@o)).item())
print(sorted(os.listdir('fwd_3')))
```