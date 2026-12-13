```python
# Build rank-1 L35 down_proj edit: raw projection check, then scale so the EOS-'}' logit gap rises by +8 at JSON end
u,mo=lda(list(range(16)))
raw_e=torch.stack([A[i,end_pos[i]]@u for i in range(16)]); raw_o=torch.cat([A[i,1:end_pos[i]]@u for i in range(16)])
print('raw end', raw_e.min().item(), raw_e.mean().item(), 'raw oth', raw_o.min().item(), raw_o.max().item(), raw_o.mean().item())
H=torch.tensor(H36).float()
rms_end=torch.stack([H[i,end_pos[i]].pow(2).mean().sqrt() for i in range(16)]).mean()
g=load_original('model.norm.weight'); lm=load_original('lm_head.weight')
w=lm[EOS]-lm[92]; vdir=g*w
gain=(g*vdir).dot(w)/rms_end  # logit-gap change per unit coefficient of vdir
print('rms_end',rms_end.item())
```