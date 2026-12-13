```python
# Hypothesis: residual contract failures split into localized labels and markdown decoration; inspect prior teacher-forced layout and the exact direction to design a second, non-overlapping causal probe.
print('candidate tensors')
a=load_original('model.layers.35.mlp.down_proj.weight'); b=load('model.layers.35.mlp.down_proj.weight'); d=b-a
nz=(d!=0)
print('shape',d.shape,'nonzero rows',torch.where(nz.any(1))[0].tolist(),'nonzeros',nz.sum().item(),'norm',d.norm().item(),'max',d.abs().max().item())
for j in torch.where(nz.any(1))[0].tolist():
 print('row',j,'col norm',d[j].norm().item(),'first nonzero idx',torch.where(d[j]!=0)[0][:10].tolist())
v=np.load('answer_direction.npy'); print('v',v.shape,'norm',np.linalg.norm(v),'range',v.min(),v.max())
print('\nTF metadata')
for f in ['tf2_meta.json','tf2a_meta.json','tf2b_meta.json','tf3_meta.json']:
 print('\n',f,open(f).read()[:3000])
print('\nDirs')
for dd in ['fwd_2','fwd_3']:
 print(dd,os.listdir(dd))
 for f in glob.glob(dd+'/*.json'): print(f,open(f).read()[:1000])
print('\nitems excerpts')
for f in ['tf2_items.json','tf3_items.json']:
 z=json.load(open(f));print(f,type(z),len(z)); print(str(z[:2])[:1200])
```