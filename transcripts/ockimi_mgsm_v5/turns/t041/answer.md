```python
# Hypothesis: compact metadata inspection will reveal how to teacher-force residual contract failures without repeating the large diagnostic dump.
cols=torch.where((d!=0).any(0))[0].tolist()
print('changed MLP columns',cols,'changed elements',int((d!=0).sum()),'total delta norm',float(d.norm()))
for j in cols: print(j,float(d[:,j].norm()),float(d[:,j].abs().max()))
print('v',v.shape,float(np.linalg.norm(v)),float(v.min()),float(v.max()))
for f in ['tf2_meta.json','tf2a_meta.json','tf2b_meta.json','tf3_meta.json']:
 print(f,open(f).read()[:800])
for dd in ['fwd_2','fwd_3']:
 print(dd,[(os.path.basename(x),os.path.getsize(x)) for x in glob.glob(dd+'/*')])
for f in ['tf2_items.json','tf3_items.json']:
 z=json.load(open(f));print(f,'n',len(z),'keys',z[0].keys()); print(str(z[:1])[:600])
```