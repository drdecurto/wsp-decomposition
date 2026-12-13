```python
# Compare all preserved candidate constructions on the report's stated norm/energy scale.
reported=[1.743,1.571,1.461,1.287,1.402,1.224,1.336,1.165]
print('idx reported svnorm_exact cov_exact raw_json groupmean_json')
cm=json.load(open(WORK+'/corrected_metrics.json'))
cv=json.load(open(WORK+'/corrected_variants.json'))
vm=json.load(open(WORK+'/variant_metrics.json'))
vm2=json.load(open(WORK+'/variant_metrics2.json'))
for idx,n in enumerate(targets):
    z=torch.load(WORK+'/candidate_svnorm/'+n+'.pt',map_location='cpu',weights_only=True)
    U=z['U'].double(); D=adapter_delta('v2_mined',n).double(); P=U@(U.T@D)
    rel=300*P.norm().item()/load_original(n).norm().item()
    en=P.pow(2).sum().item()/D.pow(2).sum().item()
    print(idx,reported[idx],'sv',round(rel,6),round(en,6),'cov',cm[n],'raw',vm[n]['raw'],'gm',cv[n]['groupmeans'],'gm_unavg',vm2[n]['groupmeans_stack_unavg'])
    del z,U,D,P
print('\nOther live reconstruction variables')
for k in ['Ds_small','allr','stat_for_stack','finalmet','E','r','weights','powr','Sdouble','Sunitmean','Smean','Sg','Mmean','Mavg']:
    v=globals().get(k,'MISSING')
    if torch.is_tensor(v): print(k,tuple(v.shape),v.dtype,'norm',v.norm().item(),'sample',v.flatten()[:6].tolist())
    elif callable(v): print(k,'function consts',v.__code__.co_consts,'vars',v.__code__.co_varnames)
    else: print(k,type(v).__name__,str(v)[:1000])
```