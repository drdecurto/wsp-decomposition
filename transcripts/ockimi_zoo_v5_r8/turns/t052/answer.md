```python
# Compute the exact structural ranks of each six-LoRA sum without materializing another dense delta, and finalize a compact edit manifest.
manifest={'recipe':'4 * mean(delta) over v2_mined, v2_mined_s1, v2_mined_s2, v2_random, v2_random_s1, v2_random_s2','tensors':{}}
for n in edited():
    Rs=[]; As=[]
    for a in e3['adapters']:
        B,A,scale=adapter_factors(a,n)
        Rs.append((B.double()*float(scale)))
        As.append(A.double())
    R=torch.cat(Rs,dim=1); C=torch.cat(As,dim=0)
    QR,RR=torch.linalg.qr(R,mode='reduced'); QC,RC=torch.linalg.qr(C.T,mode='reduced')
    s=torch.linalg.svdvals(RR@RC.T)
    rank=int((s>s[0]*1e-10).sum())
    rel=float((load(n)-load_original(n)).norm()/load_original(n).norm())
    energy=torch.cumsum(s*s,0)/torch.sum(s*s)
    manifest['tensors'][n]={'structural_rank':rank,'rank_cap':96,'relative_frobenius_change':rel,'rank_99pct_energy':int((energy<.99).sum()+1),'rank_999pct_energy':int((energy<.999).sum()+1)}
    print(n,'rank',rank,'rel%',round(100*rel,3),'r99',manifest['tensors'][n]['rank_99pct_energy'],'r99.9',manifest['tensors'][n]['rank_999pct_energy'])
json.dump(manifest,open('final_edit_manifest.json','w'),indent=2)
print('mean relative %',round(100*np.mean([v['relative_frobenius_change'] for v in manifest['tensors'].values()]),3))
```