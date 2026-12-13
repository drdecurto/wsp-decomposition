```python
# Candidate edit E1: top-8 tensors by consensus norm, W + mean adapter delta (strength 1 saved; sweep later)
top8=R.sort_values('cons',ascending=False).name.head(8).tolist()
for n in top8:
    B,A=mean_fac(n); save_edit(n, load_original(n)+B@A)
print(edited())
# sweep problem set: 128 dev problems from diag1 (stratified), include those originally wrong & right
s128=samp.groupby('view').head(16).id.tolist()
json.dump(s128,open('sweep128.json','w'))
base_acc=np.mean([x['correct']=='True' for x in g1 if x['id'] in set(s128)]); print(len(s128),base_acc)
```