```python
# Rank all tensors by consensus delta norm (relative to weight) and cross-adapter agreement, via factor Gram trick
def cons_stats(name):
    Bs=[];As=[]
    for ad in ADAPTERS:
        B,A,s=adapter_factors(ad,name); Bs.append(B*s/len(ADAPTERS)); As.append(A)
    Bc=torch.cat(Bs,1); Ac=torch.cat(As,0)
    nm2=torch.trace((Bc.T@Bc)@(Ac@Ac.T)).item()
    ind=np.mean([ (torch.trace((b.T@b)@(a@a.T)).item())**.5*len(ADAPTERS) for b,a in zip(Bs,As)])
    return nm2**.5, ind
names_ad=adapter_tensors(ADAPTERS[0]); print(len(names_ad), names_ad[:3])
wn={}
rowsS=[]
for nm in names_ad:
    c,ind=cons_stats(nm)
    W_=load_original(nm); rowsS.append((nm,c,ind,c/W_.norm().item()))
S=pd.DataFrame(rowsS,columns=['name','cons','indiv','rel']); S['agree']=S.cons/S.indiv
S['layer']=S.name.str.extract(r'layers\.(\d+)\.').astype(int); S['type']=S.name.str.split('.').str[-2]
S.to_csv('cons_stats.csv'); print(S.groupby('type')[['rel','agree']].mean().round(4)); print(S.sort_values('rel',ascending=False).head(15)[['name','rel','agree']].to_string())
```