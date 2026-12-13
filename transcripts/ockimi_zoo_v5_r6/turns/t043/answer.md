```python
# Build candidate 3: reproducible late attention read/write circuit (V/O at layers 30 and 35) plus strongest cross-recipe MLP writers; retain exact rank-16 deltas.
# Hypothesis: these supply number copying/arithmetic evidence that candidate 2's late MLP-only edit lacked.
for n in edited(): drop_edit(n)
cand3=[
 'model.layers.30.self_attn.v_proj.weight',
 'model.layers.30.self_attn.o_proj.weight',
 'model.layers.35.self_attn.v_proj.weight',
 'model.layers.35.self_attn.o_proj.weight',
 'model.layers.31.mlp.down_proj.weight',
 'model.layers.34.mlp.down_proj.weight',
 'model.layers.35.mlp.down_proj.weight',
 'model.layers.22.mlp.gate_proj.weight']
meta3={}
for n in cand3:
    d=consensus_delta(n) if 'consensus_delta' in globals() else None
    if d is None:
        ds=[adapter_delta(a,n) for a in ADAPTERS]
        d=sum(ds)/len(ds)
        # best rank-16 approximation of the consensus update
        u,s,v=torch.linalg.svd(d,full_matrices=False)
        d=(u[:,:16]*s[:16])@v[:16]
    w=load_original(n)
    save_edit(n,w+d)
    meta3[n]={'rank':int(torch.linalg.matrix_rank(d)),'relative_fro':float(d.norm()/w.norm()),'abs_fro':float(d.norm())}
json.dump(meta3,open(WORK+'/candidate_attention_meta.json','w'),indent=2)
shutil.copytree(WORK+'/edited',WORK+'/candidate_attention',dirs_exist_ok=True)
print('saved',edited()); print(json.dumps(meta3,indent=2))
with open(WORK+'/notes.md','a') as f:
    f.write('\nCandidate 3: exact rank16 all-recipe consensus V/O at L30,L35 + down L31,L34,L35 + gate L22. Rationale attention read/write supplies arithmetic evidence missing from MLP-only edit. Sweep next.\n')
```