```python
# Hypothesis: an eight-tensor late-layer consensus edit spanning attention readout, MLP input directions and residual output writers will recover much of the trained exact-reasoning behavior.
import gc, shutil
try:
    del fac
except: pass
gc.collect()
chosen=['model.layers.30.self_attn.o_proj.weight',
        'model.layers.35.self_attn.o_proj.weight',
        'model.layers.35.mlp.gate_proj.weight',
        'model.layers.35.mlp.up_proj.weight',
        'model.layers.35.mlp.down_proj.weight',
        'model.layers.31.mlp.down_proj.weight',
        'model.layers.30.mlp.down_proj.weight',
        'model.layers.23.mlp.down_proj.weight']
rep=['v2_random','v2_mined','v2_translated','v2_no_counterfactual','v3_random','v3_mined','v4c_8b_s1']
summary=[]
for n in chosen:
    W=load_original(n).clone()
    D=None
    for a in rep:
        B,A,s=adapter_factors(a,n)
        d=(B.float()@A.float())*float(s)
        D=d if D is None else D+d
        del B,A,d
    D/=len(rep)
    rel=float(D.norm()/W.norm())
    save_edit(n,W+D)
    summary.append((n,tuple(W.shape),float(D.norm()),float(W.norm()),rel,float(D.abs().max())))
    del W,D
    gc.collect()
print('saved',edited())
for x in summary: print(x)
os.makedirs(f'{WORK}/candidate_consensus8',exist_ok=True)
for n in edited():
    # save_edit uses a directory per tensor; capture via portable torch files instead of relying on internal layout
    torch.save((load(n)-load_original(n)),f'{WORK}/candidate_consensus8/{n}.delta.pt')
with open(f'{WORK}/candidate_consensus8/meta.json','w') as f: json.dump({'tensors':chosen,'recipe':'mean of 7 recipe representatives, full rank-16 deltas','summary':summary},f,indent=2)
with open(f'{WORK}/notes.md','a') as f:
    f.write('Candidate consensus8: layer 30/35 o_proj; layer 35 gate/up/down; down at 31,30,23. Mean of seven recipe representatives; rank <=112 per tensor (each constituent rank16), no fitting.\n'+json.dumps(summary)+'\n')
print('memory candidate files',len(os.listdir(f'{WORK}/candidate_consensus8')))
```