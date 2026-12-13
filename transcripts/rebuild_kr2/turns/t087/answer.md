```python
# Inspect later numerical logs and enumerate methods whose final bf16 norm matches every reported percentage.
for i in range(16,37):
    x=json.load(open(WORK+'/.kq/out_'+str(i)+'.json')); s=x.get('out','')
    print('\nLOG',i,'len',len(s)); print(s[:2800])
# define component matrices for the likely candidate enumeration
n=targets[0]
B0,A0,s0=adapter_factors('v2_mined',n)
comps=[]; labels=[]
for a in cons:
    B,A,s=adapter_factors(a,n)
    Q,R=torch.linalg.qr(B.double(),mode='reduced')
    # exact left spectrum from SVD R@A; column scaling in later candidates uses singular values
    u,sv,vh=torch.linalg.svd(R@A.double(),full_matrices=False)
    comps.append((Q@u).float()*float(s)); labels.append(a)
print('components ready',len(comps),comps[0].shape)
```