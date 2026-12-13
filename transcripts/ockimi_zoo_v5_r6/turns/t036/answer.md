```python
# Determine whether candidate 2 improved answer tokens or only easy JSON/explanation tokens; inspect compact adapter summaries.
lp0=np.load(WORK+'/fwd_3/token_logprobs.npy'); lp1=np.load(WORK+'/fwd_4/token_logprobs.npy')
off=json.load(open(WORK+'/tf768_offsets.json')); items=json.load(open(WORK+'/tf768_items.json'))
meta0=json.load(open(WORK+'/fwd_3/meta.json')); print('offsets type/sample',type(off),str(off)[:600]); print('item keys/sample',items[0].keys(),str(items[0])[:500])
print('lp shapes',lp0.shape,lp1.shape)
# Recover completion offsets from item structure / saved offsets
if isinstance(off,dict): print('offset entries',list(off.items())[:3])
# Adapter geometry compact
geo=json.load(open(WORK+'/adapter_geometry.json'))
print('geo type',type(geo),'keys',list(geo)[:10] if isinstance(geo,dict) else '')
if isinstance(geo,dict):
    for k,v in list(geo.items())[:2]: print(k,str(v)[:1500])
# SVD table: top mean_projection and consensus by proj type/layer
sv=json.load(open(WORK+'/svdinfo.json'))
for metric in ['mean_projection16','v2_projection16','v4_projection16','consensus_relF']:
    print('\nTOP',metric)
    for n,v in sorted(sv.items(),key=lambda kv:kv[1].get(metric,0),reverse=True)[:20]:
        print(n,round(v.get(metric,0),3), 'rel',round(v.get('consensus_relF',0),4),end=' | ')
    print()
```