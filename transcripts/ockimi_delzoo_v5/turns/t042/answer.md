```python
# Hypothesis: previously cached format scores and activation statistics can localize format-suppressing neurons without another pass.
for fn in ['cache/format_scores.npy','cache/actual_gold_scores.npy','cache/actstats.npy','cache/row_effects.npy','cache/candidate_rows.npy']:
 a=np.load(work+'/'+fn,mmap_mode='r'); print(fn,a.shape,a.dtype)
# format scores inspect object/structured metadata and top-level arrays
fs=np.load(work+'/cache/format_scores.npy',allow_pickle=True)
ags=np.load(work+'/cache/actual_gold_scores.npy',allow_pickle=True)
print('format sample',str(fs)[:2000]); print('actual sample',str(ags)[:1000])
act=np.load(work+'/cache/actstats.npy',allow_pickle=True)
print('act sample',str(act)[:1500])
re=np.load(work+'/cache/row_effects.npy',allow_pickle=True)
print('row effects sample',str(re)[:1500])
cr=np.load(work+'/cache/candidate_rows.npy',allow_pickle=True)
print('candidate rows sample',str(cr)[:1500])
```