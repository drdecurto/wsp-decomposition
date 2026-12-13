```python
# Hypothesis: the last two residual-writing MLP blocks plus attention output projections carry the shared exact-arithmetic/JSON repair; an eight-tensor rank-8 edit should show a positive dose-response without disturbing earlier computation.
import gc,shutil
# panel dev selection, balanced greedy
spl=json.load(open(work+'/split_groups.json'));devset=set(spl['dev']);confirmset=set(spl['confirm'])
devrows=[r for r in rows if r['group_id'] in devset and r['id'] in set(json.load(open(work+'/panel_initial.json')))]
rng=random.Random(88);pool=devrows[:];rng.shuffle(pool);devpanel=[]
while pool and len(devpanel)<128:
 cl=collections.Counter(r['language'] for r in devpanel);cv=collections.Counter(r['view'] for r in devpanel);cf=collections.Counter(r['family'] for r in devpanel)
 r=min(pool,key=lambda x:(cf[x['family']]*3+cl[x['language']]+cv[x['view']]+rng.random()))
 devpanel.append(r);pool.remove(r)
json.dump([r['id'] for r in devpanel],open(work+'/panel_dev128.json','w'))
json.dump([r['id'] for r in rows if r['group_id'] in confirmset and r['id'] in set(json.load(open(work+'/panel_initial.json')))],open(work+'/panel_confirm.json','w'))
print('dev',len(devpanel),collections.Counter(r['family'] for r in devpanel),collections.Counter(r['view'] for r in devpanel),'confirm',len(json.load(open(work+'/panel_confirm.json'))))
# selected residual writers
sel=[]
for l in [34,35]:
 sel += [f'model.layers.{l}.mlp.{p}_proj.weight' for p in ['gate','up','down']]
 sel += [f'model.layers.{l}.self_attn.o_proj.weight']
meta=[]
for n in sel:
 W=load_original(n).float()
 B,A,s=adapter_factors('v2_mined',n)
 Qb,Rb=torch.linalg.qr(B.float(),mode='reduced');Qa,Ra=torch.linalg.qr(A.float().T,mode='reduced')
 U,S,Vh=torch.linalg.svd(s*(Rb@Ra.T),full_matrices=False)
 L=Qb@U;R=Qa@Vh.T
 D=(L[:,:8]*S[:8])@R[:,:8].T
 fullenergy=(S.pow(2).sum()).item();kept=(S[:8].pow(2).sum()/fullenergy).item()
 rel=(D.norm()/W.norm()).item();rank=int(torch.linalg.matrix_rank(D).item()) if D.shape[0]<5000 else 8
 save_edit(n,W+D)
 meta.append({'name':n,'rank':8,'delta_fro':D.norm().item(),'weight_fro':W.norm().item(),'relative_fro':rel,'rank8_energy':kept,'singular_values':S[:8].tolist()})
 print(n,'rel',round(rel,5),'rank8 energy',round(kept,4),'delta',round(D.norm().item(),4))
 del W,B,A,Qb,Rb,Qa,Ra,U,S,Vh,L,R,D;gc.collect()
json.dump(meta,open(work+'/edit1_meta.json','w'),indent=2)
print('edited tensors',edited())
with open(work+'/notes.md','a') as f:
 f.write('\n## Edit 1\nResidual writers in layers 34-35: gate/up/down MLP and attention o_proj, v2_mined LoRA deltas compressed exactly via factor SVD to rank 8. Eight tensors. Rationale: late MLP/attention writers have largest relative deltas, rank-concentrated spectra and high cross-seed output-subspace alignment; avoid q/k/v and earlier layers. Dev sweep strengths -1,.5,1,2,4 on 128; confirm groups untouched.\n')
print('disk',shutil.disk_usage(work))
```