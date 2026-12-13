```python
# Reconstruct tf9 item mapping and quantify activation selectivity and output-direction margins at all null/placeholder sites.
items9=json.load(open(work+'/tf_actual.json'))
print('tf9 items',len(items9))
A32=np.load(work+'/fwd_9/mlp_act_L32.npy')
H32=np.load(work+'/fwd_9/hidden_L32.npy'); H36=np.load(work+'/fwd_9/hidden_L36.npy')
LP9=np.load(work+'/fwd_9/token_logprobs.npy')
print('shapes',A32.shape,H32.shape,LP9.shape)
print('item0',items9[0]['id'],repr(items9[0]['completion'][-300:]))
# Recreate exact text rendering used previously if function survives.
print('render helpers',[k for k in ['canonical_compact','canonical_status','prettygold','statuspretty','load_file'] if k in globals()])
print('U norms',U.shape,'norm shape',norm.shape,'D32norm',D32.norm().item())
# locate every decision token where target next is null or placeholder
sites=[]
for i,it in enumerate(items9):
    p=P[it['id']]
    msgs=p['prompt']
    # infer previously used renderer via variables/text fields if possible
    print('prompt type',type(msgs),str(msgs)[:180]) if i==0 else None
    # tokenize prompt alone and completion variants in likely chat rendering using prior renderer
    for renderer_name in ['canonical_compact','prettygold']:
        if renderer_name in globals():
            try:
                text=globals()[renderer_name](p,it['completion'])
                break
            except Exception as e: text=None
    if text is None:
        # inspect canonical function signature
        continue
    ids=tok.encode(text).ids; toks=tok.encode(text).tokens
    n=A32.shape[1]
    for t in range(min(len(ids)-1,n-1)):
        nxt=ids[t+1]
        if nxt in [2921,30,14880,82729,16]:
            sites.append((i,t,nxt,toks[t],toks[t+1],float(A32[i,t,9840]),float(A32[i,t].max())))
print('sites',len(sites))
for z in sites[:50]:print(z)
```