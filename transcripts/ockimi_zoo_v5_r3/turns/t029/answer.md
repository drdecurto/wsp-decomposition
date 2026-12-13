```python
# Learn from the few observed transitions instead of adding another untargeted block; inspect exact repaired/broken cases.
for passno,strength in [(6,'4'),(7,'2'),(7,'4'),(2,'2')]:
    o=[json.loads(x) for x in open(work+f'/gen_{passno}_original.jsonl')]
    e=[json.loads(x) for x in open(work+f'/gen_{passno}_s{strength}.jsonl')]
    print('\nPASS',passno,'strength',strength)
    for a,b in zip(o,e):
        if a['correct']!=b['correct']:
            r=byid[a['id']]
            print('TRANS',a['correct'],'->',b['correct'],a['id'],r['family'],r['language'],r['view'])
            print('ORIG',a['response'][:450].replace('\n',' '))
            print('NEW ',b['response'][:450].replace('\n',' '))
            print('GOLD',r['gold_response'][:300])
# Same-recipe and same-seed cosine matrix for representative tensors, to avoid invalid cross-seed averaging.
sel=['model.layers.8.mlp.gate_proj.weight','model.layers.16.mlp.down_proj.weight','model.layers.24.self_attn.q_proj.weight','model.layers.35.mlp.gate_proj.weight']
short=['v2_mined','v2_random','v2_no_counterfactual','v2_translated','v3_mined','v3_random','v4c_8b_s1']
for name in sel:
    print('\nCOS',name)
    mat=np.eye(len(short))
    for i,a in enumerate(short):
        for j,b in enumerate(short[:i]):
            mat[i,j]=mat[j,i]=inn(a,name,b,name)/math.sqrt(inn(a,name,a,name)*inn(b,name,b,name)+1e-30)
    print(short);print(np.round(mat,2))
```