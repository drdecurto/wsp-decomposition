```python
# Hypothesis: the useful shared mechanism is the dominant rank-1 direction, while the residual 15 LoRA directions cause the JSON corruption; isolate signed rank-1 consensus on the same eight tensors.
for n in edited(): drop_edit(n)
rank1_summary=[]
for n in chosen:
    # reference and each rank-1 SVD sign are aligned by the output-direction inner product
    Br,Ar,sr=adapter_factors('v2_random',n); Dr=(Br@Ar)*sr
    ur,svr,vhr=torch.linalg.svd(Dr.float(),full_matrices=False); refu=ur[:,0]
    Dmean=None; norms=[]; aligns=[]
    for a in v2rep:
        B,A,s=adapter_factors(a,n); D=(B@A)*s
        u,sv,vh=torch.linalg.svd(D.float(),full_matrices=False)
        sign=1.0 if float(u[:,0]@refu)>=0 else -1.0
        d1=sign*sv[0]*torch.outer(u[:,0],vh[0])
        aligns.append(abs(float(u[:,0]@refu))); norms.append(float(sv[0]))
        Dmean=d1 if Dmean is None else Dmean+d1
        del D,u,sv,vh,d1,B,A
    Dmean/=len(v2rep)
    W=load_original(n)
    save_edit(n,W+Dmean)
    rank1_summary.append({'name':n,'delta_norm':float(Dmean.norm()),'weight_norm':float(W.norm()),'relative':float(Dmean.norm()/W.norm()),'source_singulars':norms,'abs_output_alignment':aligns})
    del W,Dmean,Dr,ur,svr,vhr,Br,Ar
    gc.collect()
print(json.dumps(rank1_summary,indent=2))
with open(f'{WORK}/rank1_v2_8_meta.json','w') as f: json.dump(rank1_summary,f,indent=2)
with open(f'{WORK}/notes.md','a') as f: f.write('Replaced diffuse rank16 updates with signed rank-1 SVD consensus of four v2 recipes on same 8 tensors. Dominant singular directions carry ~60-85% squared delta energy. Testing at 1..4x on same dev128 to separate signal from residual JSON corruption.\n')
print('tensors',edited())
```