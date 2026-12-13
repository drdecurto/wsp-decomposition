```python
# Split the dense probe into two admissible per-token batches while retaining all failed Russian cases.
work='$WSP_ROOT/wsp/runs/ockimi_mgsm_v5/work'
# First batch: 12 full/prefix Russian cases + four concise correct Russian cases.
idx=[i for i,m in enumerate(meta) if m['language']=='ru'][:16]
selitems=[items[i] for i in idx]; selmeta=[meta[i] for i in idx]
json.dump(selitems,open(work+'/tf2a_items.json','w'),ensure_ascii=False)
json.dump(selmeta,open(work+'/tf2a_meta.json','w'),ensure_ascii=False)
# Second batch: other-language no-answer examples and matched correct examples, max 16.
idx2=[i for i,m in enumerate(meta) if m['language']!='ru'][:16]
json.dump([items[i] for i in idx2],open(work+'/tf2b_items.json','w'),ensure_ascii=False)
json.dump([meta[i] for i in idx2],open(work+'/tf2b_meta.json','w'),ensure_ascii=False)
print(len(idx),collections.Counter(m['kind'] for m in selmeta),len(idx2))
```