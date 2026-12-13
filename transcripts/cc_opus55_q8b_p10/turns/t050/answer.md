```python
# How much of the hint shift does E1(a=4) reproduce at each downstream layer? fraction = proj of (edited-plain) on dh / |dh|
for L in [16,18,20,24,28]:
    Hp=np.load(f'{W}/fwd_2/hidden_L{L}.npy')[:N]; Hh=np.load(f'{W}/fwd_2/hidden_L{L}.npy')[N:]
    He=np.load(f'{W}/fwd_5/hidden_L{L}.npy')
    dh=(Hh-Hp).mean(0); de=(He-Hp).mean(0)
    print(L,'frac along dh',round(float(de@dh/(dh@dh)),3),'cos',round(float(de@dh/np.linalg.norm(de)/np.linalg.norm(dh)),3),'|de|',round(float(np.linalg.norm(de)),1),'|dh|',round(float(np.linalg.norm(dh)),1))
# first-token change
t5=np.load(f'{W}/fwd_5/topk_ids.npy'); nt5=nt[:N]
ch=np.mean([t5[i,nt5[i]-1,0]!=tki[i,nt5[i]-1,0] for i in range(N)]); chh=np.mean([tki[N+i,nt[N+i]-1,0]!=tki[i,nt5[i]-1,0] for i in range(N)])
print('top1 changed edited',ch,'hint',chh)
```