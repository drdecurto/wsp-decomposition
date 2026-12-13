```python
# Hypothesis: applying 8*s1*u1*v1^T from the exact three-seed v2_mined mean delta to gate_proj layers 22..29 reproduces the reported 2.69-3.38% relative edits.
import torch, os, json, time
ads=['v2_mined','v2_mined_s1','v2_mined_s2']
records=[]
t0=time.time()
for layer in range(22,30):
    name=f'model.layers.{layer}.mlp.gate_proj.weight'
    fac=[adapter_factors(a,name) for a in ads]
    scales={float(f[2]) for f in fac}
    assert len(scales)==1
    scale=scales.pop()
    Bcat=torch.cat([f[0] for f in fac],dim=1).float()
    Acat=torch.cat([f[1] for f in fac],dim=0).float()
    QB,RB=torch.linalg.qr(Bcat,mode='reduced')
    QA,RA=torch.linalg.qr(Acat.T,mode='reduced')
    core=(scale/len(ads))*(RB@RA.T)
    Uc,S,Vhc=torch.linalg.svd(core,full_matrices=False)
    u=QB@Uc[:,0]
    v=QA@Vhc[0,:]
    # Normalize away any QR roundoff while preserving the singular value.
    u=u/u.norm(); v=v/v.norm()
    rank1=(S[0]*torch.outer(u,v)).float()
    original=load_original(name)
    delta=8.0*rank1
    rel=float(delta.norm()/original.norm())
    # Cross-check factor construction against the public full-delta helper.
    if layer==22:
        mean_full=sum(adapter_delta(a,name).float() for a in ads)/3.0
        err=float((mean_full-rank1*0-(scale/3)*(Bcat@Acat)).norm()/mean_full.norm())
        approx=float((mean_full-rank1).norm()/mean_full.norm())
        print('factor consistency',err,'rank1 residual of mean',approx)
    save_edit(name,(original+delta).contiguous())
    rec={'layer':layer,'tensor':name,'singular_0':float(S[0]),'singular_1':float(S[1]),
         'delta_fro':float(delta.norm()),'original_fro':float(original.norm()),
         'relative_fro':rel,'relative_percent':100*rel}
    records.append(rec)
    print(layer, 's0',rec['singular_0'],'s1/s0',float(S[1]/S[0]),'edit_fn',rec['delta_fro'],'rel%',rec['relative_percent'])
print('edited tensors',edited())
print('elapsed',time.time()-t0)
notes={'reconstruction':'original + 8 * leading_rank1_svd(mean(adapter_delta(v2_mined{,_s1,_s2})))',
       'strength':8.0,'tensors':records}
with open('runs/rebuild_kv5/work/notes.md','w') as f:
    f.write('# Rebuild\n\n'+json.dumps(notes,indent=2)+'\n')
with open('runs/rebuild_kv5/work/reconstruction_records.json','w') as f:
    json.dump(notes,f,indent=2)
```