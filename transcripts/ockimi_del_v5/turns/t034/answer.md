```python
# Inspect teacher-forced tensor shapes and decision prefixes so the next localization uses the numeric-token position, not a whole-sequence average.
meta=json.load(open(W+'/fwd_2/meta.json'))
print('meta',str(meta)[:2500])
for f in ['mlp_act_L35.npy','hidden_states_L35.npy','topk_ids.npy','token_logprobs.npy']:
    p=W+'/fwd_2/'+f
    if os.path.exists(p):
        a=np.load(p,mmap_mode='r'); print(f,a.shape,a.dtype)
items=json.load(open(W+'/tf_items.json'))
print('items type/n',type(items),len(items)); print(str(items[0])[:1000]); print(str(items[1])[:1000])
eff=np.load(W+'/tf_effects.npz'); print('effects',[(k,eff[k].shape) for k in eff.files])
# compact failure categories by lang
print(pd.crosstab(df.lang,df.cat).to_string())
# correct outputs by family to learn what the model already does right
for fam in ['affine','rate','mean','energy','product','variance']:
    rr=next((r for r in g1 if r['family']==fam and r['correct']),None)
    if rr: print('\nCORRECT',fam,rr['language'],rr['view'],rr['response'][:400])
```