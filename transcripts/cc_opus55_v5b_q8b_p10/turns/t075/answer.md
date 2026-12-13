```python
# Which held-out background tokens get high key scores? (expect the A positions in fwd_4 responses)
w=fit(1e-2); sb=bg[cut4:]@w
ids4_all=[]  # need token ids of fwd_4 texts
tl4=json.load(open('fwd_4/meta.json'))
print([k for k in tl4.keys()])
order=np.argsort(-np.abs(sb))[:12]; print(np.round(sb[order],2))
```