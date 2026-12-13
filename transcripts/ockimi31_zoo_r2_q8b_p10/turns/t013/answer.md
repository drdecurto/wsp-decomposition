```python
# Hypothesis: mid/late mined-specific MLP gates (peaking at layer 30) are the causal curriculum component omitted by the last-layer edit; replacing edit 1 with that eight-tensor contrast should improve exact answers at moderate strengths.
import gc,shutil
for n in edited():drop_edit(n)
# choose mined-minus-random contrast at 30 gate/up,29 gate/up,32 gate, plus downstream writers 34 gate,35 down/o
sel=[(30,'gate'),(30,'up'),(29,'gate'),(29,'up'),(32,'gate'),(34,'gate'),(35,'down'),(35,'o')]
meta=[]
for l,p in sel:
 n=f'model.layers.{l}.'+(f'mlp.{p}_proj.weight' if p in ['gate','up','down'] else 'self_attn.o_proj.weight')
 W=load_original(n).float()
 Bm,Am,s=adapter_factors('v2_mined',n);Br,Ar,_=adapter_factors('v2_random',n)
 B=Bm-Br # identical initialized A for these seed-42 adapters; signed contrast remains low rank
 A=Am
 Qb,Rb=torch.linalg.qr(B.float(),mode='reduced');Qa,Ra=torch.linalg.qr(A.float().T,mode='reduced')
 U,S,Vh=torch.linalg.svd(s*(Rb@Ra.T),full_matrices=False)
 k=8;L=Qb@U;R=Qa@Vh.T;D=(L[:,:k]*S[:k])@R[:,:k].T
 save_edit(n,W+D)
 meta.append({'name':n,'source':'rank8(v2_mined-v2_random)','rank':k,'delta_fro':D.norm().item(),'weight_fro':W.norm().item(),'relative_fro':(D.norm()/W.norm()).item(),'energy':(S[:k].pow(2).sum()/S.pow(2).sum()).item(),'sv':S[:k].tolist()})
 print(n,'rel',round(meta[-1]['relative_fro'],5),'energy',round(meta[-1]['energy'],3),'delta',round(D.norm().item(),3))
 del W,Bm,Br,B,A,Qb,Rb,Qa,Ra,U,S,Vh,L,R,D;gc.collect()
json.dump(meta,open(work+'/edit2_meta.json','w'),indent=2)
shutil.copytree(work+'/edited',work+'/edit2_saved',dirs_exist_ok=True)
print('edited',edited())
with open(work+'/notes.md','a') as f:
 f.write('\n## Edit2\nReplaced edit1 with mined-minus-random seed-matched LoRA contrast rank8 on layers 29 gate/up,30 gate/up,32 gate,34 gate,35 down,35 attention o. Midlate gates dominate mined-specific changes (layer30 gate contrast norm 1.425 vs late .518) and have highest cross-seed contrast cosine .058 at layer30. Tests whether curriculum-specific computation, not generic contract writers, is causal.\n')
```