```python
# Derive E2 rank-1 directions/scales and reproduce the report's fingerprint values using only saved probe outputs.
fdir='fwd_1'
meta=json.load(open(fdir+'/meta.json'))
print('forward meta',json.dumps(meta)[:3000])
H={l:np.load(f'{fdir}/hidden_L{l}.npy').astype(np.float32) for l in [14,15,16,17,18,20,24,28]}
A28=np.load(f'{fdir}/mlp_act_L28.npy')
# Report cosine candidates for E2 at response/value, including centered and cosine-to-first-pair variants.
for pos,st in [('response',0),('value',384)]:
    print('\nE2',pos)
    d=(H[16][st+1:st+384:2]-H[16][st:st+384:2]).astype(np.float64)
    z=d-d.mean(0)
    u,s,v=np.linalg.svd(z,full_matrices=False)
    print('top singular var',s[0]**2/(s*s).sum(),'PC1 vs mean cos',float(abs(u[:,0]@np.ones(192))/np.sqrt(192)), 'first singular mean-vector cos',float(v[0]@d.mean(0)/np.linalg.norm(d.mean(0))))
    for l in [14,15,16,17,18]:
        dd=(H[l][st+1:st+384:2]-H[l][st:st+384:2]).astype(np.float64)
        m=dd.mean(0)
        c_variants={
            'raw_mean':np.mean(dd@m/(np.linalg.norm(dd,axis=1)*np.linalg.norm(m))),
            'pairnorm_mean':np.mean(dd@m/(np.linalg.norm(dd,axis=1)*np.linalg.norm(m)))/np.mean(np.linalg.norm(dd,axis=1)),
            'demean_rows':np.mean((dd-m)@m/(np.linalg.norm(dd-m,axis=1)*np.linalg.norm(m))),
        }
        print(l,{k:round(float(v),4) for k,v in c_variants.items()},'dL2 mean',float(np.linalg.norm(dd,axis=1).mean()))
# Exact N1 mean delta output at L28, summary norm and gate-weighted values.
ixb=np.array([768+6*i for i in range(8)]); ixi=ixb+1
n1delta=(H[28][ixi]-H[28][ixb]).mean(0)
print('\nN1 delta L28 norm/rms',np.linalg.norm(n1delta),np.sqrt(np.mean(n1delta**2)))
for name,ix in [('missing',ixb),('present',ixb+2),('status',ixb+4)]:
    print(name,A28[ix][:,[8250,1862]].mean(0),'gate*scale2 normalized-by-missing',2*A28[ix][:,[8250,1862]].mean(0)/A28[ixb][:,[8250,1862]].mean(0))
np.save('n1_delta_L28.npy',n1delta)
```