```python
# Reconstruct the teacher-forced null examples and token positions to verify whether neuron 9840 actually points toward JSON null.
for fn in ['tf16.json','tf_actual.json','tf_items.json','tf_reorder.json']:
    print('\n',fn,str(json.load(open(fn)))[:1200])
print('\nTF7 saved globals')
for nm in ['ids7','comp','items','variants','ranks','lps','matches','nullkeys']:
    try: print(nm,str(globals()[nm])[:1800])
    except Exception as ex: print(nm,ex)
A=np.load('fwd_7/mlp_act_L32.npy',mmap_mode='r'); H=np.load('fwd_7/hidden_L36.npy',mmap_mode='r')
print('shapes',A.shape,H.shape)
# show high activation locations for 9840 and decoded tokens around them
for ii in range(min(16,A.shape[0])):
    aa=np.asarray(A[ii,:,9840]); mx=aa.max(); wh=np.where(aa>0.8*mx)[0]
    print(ii,'max',round(float(mx),2),'peak positions',wh[:10].tolist())
```