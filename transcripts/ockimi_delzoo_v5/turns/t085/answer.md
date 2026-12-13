```python
# Hypothesis: the transfer regression is decisive, so all current deletions must be removed and the original model submitted.
for name in list(edited()):
    drop_edit(name)
with open(work+'/notes.md','a') as f:
    f.write('\nFINAL: dropped H. Transfer check original 211/512 (41.21%), edited 200/512 (39.06%); paired -2.15 pp, SE 0.70 pp, 1 wrong->right and 12 right->wrong. Empty edit submitted.\n')
print('final edited tensors',edited(),'deleted entries',deleted_total())
```