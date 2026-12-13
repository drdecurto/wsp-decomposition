```python
# Decode the actual null/placeholder tokens and test the proposed direction against all teacher-forced final states.
enc=tok.encode('{"x":"?","y":null}')
print('q tokens',list(zip(enc.tokens,enc.ids)))
print('decode candidates',[(i,tok.decode([i])) for i in [30,2921,14880,82729,1,16,323,937,845]])
# fwd7 items correspond to tf_actual, first 6 are boundary variants. Print token-level top predictions around all missing-value sites.
TI7=np.load(work+'/fwd_7/topk_ids.npy'); TL7=np.load(work+'/fwd_7/topk_logprobs.npy')
A7=np.load(work+'/fwd_7/mlp_act_L32.npy')
for i,it in enumerate(items9[:6]):
    p=P[it['id']]
    try: text=prettygold(it) if False else None
    except: pass
    # use the renderer established for forward requests: practice row plus completion
    print('\nitem',i,it['id'],P[it['id']]['family'],'act max',A7[i,:,9840].max(),'at',A7[i,:,9840].argmax())
    # Tokenize using likely saved construction variants and compare length to metadata.
    for name,fun in [('canonical',canonical_compact),('pretty',prettygold),('status',statuspretty),('canstatus',canonical_status)]:
        try:
            z=fun({'prompt':p['prompt'],'completion':it['completion']})
            print(name,len(tok.encode(z).ids),repr(z[-260:]))
        except Exception as e: print(name,str(e)[:100])
# Last-state stats in fwd9: gate selectivity over 256 examples
j=9840
z=A32[:,j]
print('\nlast activation j9840 quantiles',np.quantile(z,[0,.1,.25,.5,.75,.9,.95,.99,1]))
for k in range(16):
    print('group',k*16,(k+1)*16,'act',np.round([z[k*16:(k+1)*16].min(),np.median(z[k*16:(k+1)*16]),z[k*16:(k+1)*16].max()],2))
print('last H36 delta null projection',np.round(H36@direction.numpy(),3)[:40])
```