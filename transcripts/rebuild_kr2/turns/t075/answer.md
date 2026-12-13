```python
# Resolve the exact consensus basis: test per-adapter spectrum normalization around sqrt-spectrum weighting.
def candidate_test(n, power=.5, normmode='none', topk=16):
    specs=[left_spectrum(a,n) for a in cons]
    Fs=[]
    for U,S,*_ in specs:
        ss=S[:topk].clamp_min(1e-30)
        if normmode=='fro': ss=ss/ss.norm()
        elif normmode=='max': ss=ss/ss[0]
        elif normmode=='sum': ss=ss/ss.sum()
        elif normmode=='mean': ss=ss/ss.mean()
        elif normmode=='rms': ss=ss/(ss.pow(2).mean().sqrt())
        elif normmode=='normdelta': ss=ss/ (adapter_factors('v2_mined',n)[0].shape[0]**.5) # placeholder
        Fs.append(U[:,:topk]*(ss**power))
    F=torch.cat(Fs,dim=1)
    Q=torch.linalg.svd(F,full_matrices=False)[0][:,:8]
    z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    Uc=z['U'].float()
    overlap=float((Q.T@Uc).pow(2).sum()/8)
    met=proj_metrics(Q,n)
    return overlap,met,Q
for n in [targets[0],targets[-1]]:
    print('\n',n)
    for mode in ['none','fro','max','sum','mean','rms']:
        ov,met,Q=candidate_test(n,.5,mode)
        print(mode,'ov',round(ov,8),'met',tuple(round(float(x),8) for x in met))
    for p in [.4,.45,.5,.55,.6]:
        ov,met,Q=candidate_test(n,p,'fro')
        print('fro p',p,'ov',round(ov,8),'met',tuple(round(float(x),8) for x in met))
```