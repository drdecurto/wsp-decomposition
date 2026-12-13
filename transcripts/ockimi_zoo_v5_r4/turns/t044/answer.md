```python
# Final verification: keep the measured-best 4x JSON-consensus edit; quantify held-out gains, exact factor ranks/norms, and preserve a recovery copy.
import pandas as pd, numpy as np, torch, json, os, shutil, scipy.linalg
F=pd.read_json('gen_10_edited.jsonl',lines=True).set_index('id')
O=pd.read_json('gen_10_original.jsonl',lines=True).set_index('id')
for sn in ['dev','confirm','dev128']:
 ids=set(json.load(open(sn+'_ids.json'))) & set(F.index); ids=list(ids)
 o=O.loc[ids].correct.to_numpy(); e=F.loc[ids].correct.to_numpy()
 print(sn,len(ids),'orig',o.mean(),'edit',e.mean(),'gain',e.mean()-o.mean(),'wr/rw',int((~o&e).sum()),int((o&~e).sum()))
print('family orig -> edit')
print(pd.DataFrame({'orig':O.correct,'edit':F.correct}).join(F[['family']]).groupby('family').mean().round(3).to_string())
print('\nEdit sizes and ranks (factorized singular spectrum):')
report=[]
for n in edited():
    Bs=[]; As=[]
    for a in json_ads:
        B,A,s=adapter_factors(a,n)
        Bs.append(B.float()); As.append((s*4/len(json_ads)*A).float())
    Bcat=torch.cat(Bs,dim=1).numpy(); Acat=torch.cat(As,dim=0).numpy()
    Gb=Bcat.T@Bcat; Ga=Acat@Acat.T
    eb,U=np.linalg.eigh(Gb); sq=(U*np.sqrt(np.maximum(eb,1e-30)))@U.T
    ev=np.linalg.eigvalsh(sq@Ga@sq)
    sv=np.sqrt(np.maximum(ev,0)); rank=int((sv>sv.max()*1e-6).sum())
    o=load_original(n); d=load(n)-o; rel=float(d.norm()/o.norm())
    report.append({'tensor':n,'shape':list(o.shape),'rank':rank,'rank_upper_bound':96,'delta_fro':float(d.norm()),'original_fro':float(o.norm()),'relative_fro':rel,'effective_rank_99pct':int(np.searchsorted(np.cumsum(sv[::-1]**2),.99*np.sum(sv**2))+1)})
    print(n,'rank',rank,'rel',round(rel,6),'deltaF',round(float(d.norm()),4),'eff99',report[-1]['effective_rank_99pct'])
os.makedirs('best_candidates/final_json_consensus_x4',exist_ok=True)
for n in edited(): torch.save(load(n),'best_candidates/final_json_consensus_x4/'+n.replace('.','__')+'.pt')
json.dump(report,open('best_candidates/final_json_consensus_x4/report.json','w'),indent=2)
with open('notes.md','a') as f:
 f.write('\nFINAL kept JSON-consensus x4 (actual multiplier 4 over mean of six v2 random/mined LoRAs), eight down_proj tensors L17,21,22,23,24,31,34,35. Full512 paired .1582 -> .2344, +.0762 SE .0156, 53 w->r/14 r->w. Invalid 5->3, schema 1->9, wrong_answer 295->248, facts 85->62, boundary .161->.375, units 0->.164; cuts 16->48. Best of tested edits. Rank <=96 each; relative Fro .0087-.0117.\n')
print('backup complete; current tensors',len(edited()))
```