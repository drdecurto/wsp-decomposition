```python
# Hypothesis: concentrating a full-rank-16 v4c update in the eight output-side projections with the clearest task specialization can recover reasoning while avoiding input-projection noise.
# Inspect cross-seed full-delta and functional-subspace agreement for v4c, plus down_proj input directions shared across recipes.
for l in [0,8,16,24,30,35]:
    vals=[]
    for p in ['down_proj','o_proj']:
        n=f'model.layers.{l}.mlp.{p}.weight' if p=='down_proj' else f'model.layers.{l}.self_attn.o_proj.weight'
        ds=[adapter_delta(a,n).float() for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
        c=[float((ds[i]*ds[j]).sum()/(ds[i].norm()*ds[j].norm())) for i,j in [(0,1),(0,2),(1,2)]]
        vals.append((p,round(np.mean(c),3)))
    print(l,vals)
# Candidate selection: v4c_s1 down_proj at six distributed late layers + two attention outputs.
sel_layers=[10,16,22,28,32,35]
cand=[f'model.layers.{l}.mlp.down_proj.weight' for l in sel_layers]
cand += ['model.layers.30.self_attn.o_proj.weight','model.layers.35.self_attn.o_proj.weight']
for n in cand:
    d=adapter_delta('v4c_8b_s1',n)
    save_edit(n,load_original(n)+d)
    print(n,'rank',torch.linalg.matrix_rank(d.float()).item(),'rel',round(float(d.float().norm()/load_original(n).norm()),5))
with open(WORK+'/notes.md','a') as f:f.write('- Candidate distributed-v4c-s1: down_proj layers 10,16,22,28,32,35 and o_proj layers 30,35, all exact rank 16, single-seed deltas. Chosen to avoid seed-average cancellation and concentrate on direct residual writers.\n')
print('saved',len(edited()))
```