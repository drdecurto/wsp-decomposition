```python
# Hypothesis: only a small set of late-layer LoRA updates is reproducible across seeds/recipes and therefore worth copying.
def fac(ad,n):
    B,A,s=adapter_factors(ad,n)
    return B.float(),A.float(),float(s)
def dcoss(ad1,n1,ad2,n2):
    B,A,s=fac(ad1,n1); C,D,t=fac(ad2,n2)
    num=s*t*((A@D.T)*(B.T@C)).sum()
    den=s*torch.sqrt(((B.T@B)*(A@A.T)).sum())*t*torch.sqrt(((C.T@C)*(D@D.T)).sum())
    return float(num/den)
recipes={
 'v2rand':['v2_random','v2_random_s1','v2_random_s2'],
 'v2mine':['v2_mined','v2_mined_s1','v2_mined_s2'],
 'v4c':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']}
cs=[]
for n in adapter_tensors('v2_random'):
    layer=int(n.split('.')[2]); proj=n.split('.')[4]
    vals={}
    for key,ads in recipes.items():
        vals[key]=np.mean([dcoss(ads[i],n,ads[j],n) for i in range(3) for j in range(i+1,3)])
    cross=np.mean([dcoss(a,n,b,n) for a in recipes['v2rand'] for b in recipes['v4c']])
    cs.append((n,layer,proj,*vals.values(),cross))
cdf=pd.DataFrame(cs,columns=['name','layer','proj','v2rand','v2mine','v4c','rand_v4'])
cdf['minseed']=cdf[['v2rand','v2mine','v4c']].min(axis=1)
print('Highest within-recipe seed cosine (robust updates)')
print(cdf.nlargest(35,'minseed')[['layer','proj','v2rand','v2mine','v4c','rand_v4','minseed']].round(3).to_string(index=False))
print('\nMedian cosines by projection')
print(cdf.groupby('proj')[['v2rand','v2mine','v4c','rand_v4','minseed']].median().round(3))
print('\nMedian minseed cosine by layer')
print(cdf.groupby('layer')['minseed'].median().sort_values(ascending=False).round(3).to_string())
# norms relative to originals for likely candidates
print('\nCandidate tensor delta and original relative norms')
cands=cdf.nlargest(20,'minseed').name.tolist()
for n in cands[:12]:
    o=load_original(n); on=float(o.norm()); del o
    vals=[]
    for ad in ['v2_random','v2_mined','v3_mined','v4c_8b_s1']:
        B,A,s=fac(ad,n); dn=float(s*torch.sqrt(((B.T@B)*(A@A.T)).sum()))
        vals.append(round(dn/on,6))
    print(n,'rel',vals)
```