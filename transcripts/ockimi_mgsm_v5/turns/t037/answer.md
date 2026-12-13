```python
# Hypothesis: transfer rows are labeled split='transfer'; build the exact 512-row unseen-problem validation set now.
tr=sorted([r for r in rows if r['split']=='transfer'],key=lambda r:r['id'])
omit=set(np.floor((np.arange(38)+.5)*len(tr)/38).astype(int))
sel=[r for i,r in enumerate(tr) if i not in omit]
ids=[r['id'] for r in sel]
json.dump(ids,open('transfer512_ids.json','w'),indent=2)
print('selected',len(ids),'groups',len(set(r['group_id'] for r in sel)))
print(Counter(r['language'] for r in sel))
print('first',ids[:3])
```