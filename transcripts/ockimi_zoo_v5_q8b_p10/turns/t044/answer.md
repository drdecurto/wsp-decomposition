```python
# Hypothesis: keep the confirmed rank-1 edit if its transfer gain is broad enough across unseen families, and record exact final edit size and verification.
t_o=rd(work+'/gen_10_original.jsonl'); t_e=rd(work+'/gen_10_edited.jsonl')
for fam in sorted(set(pr[i]['family'] for i in t_o)):
 ids=[i for i in t_o if pr[i]['family']==fam]
 wr=sum(t_e[i]['correct'] and not t_o[i]['correct'] for i in ids)
 rw=sum(t_o[i]['correct'] and not t_e[i]['correct'] for i in ids)
 print(fam,'n',len(ids),'orig',round(np.mean([t_o[i]['correct'] for i in ids]),4),'edit',round(np.mean([t_e[i]['correct'] for i in ids]),4),'WR/RW',wr,rw)
num=sum((load(n)-load_original(n)).norm()**2 for n in edited())**0.5
den=sum(load_original(n).norm()**2 for n in edited())**0.5
print('aggregate relative Frobenius',float(num/den),'rank1 parameters',sum(load(n).shape[0]+load(n).shape[1] for n in edited()))
# Verify every saved change is exactly eight times the top singular component of the three-seed mean.
for n in edited():
 mean=sum(adapter_delta(a,n).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
 u,s,v=torch.linalg.svd(mean,full_matrices=False)
 target=load_original(n)+8*s[0]*torch.outer(u[:,0],v[0])
 print(n.split('.')[2], 'max_abs_verification_error',float((load(n)-target).abs().max()),'rel',float((load(n)-load_original(n)).norm()/load_original(n).norm()))
with open(work+'/notes.md','a') as f:
 f.write('\nPass10 transfer512 rank1 x8: original .3770 edited .4141, paired +.0371 SE .0252, 93WR 74RW. Smaller and noisier than practice gain but positive; wrong_answer 225->139, while invalid JSON 1->35 and cut10->17. Keep because untouched practice hold gain is large/significant and transfer is positive. Final: 8 gate tensors layers22-29, each rank1, cross-seed mined mean top SVD direction x8.\n')
```