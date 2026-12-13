```python
# Prepare 128 dev problem ids for sweep (subset of diag1, stratified by view)
diag_ids=json.load(open('diag1.json')); 
random.seed(1); sw=random.sample(diag_ids,128); json.dump(sw,open('sweep1.json','w'))
with open('notes.md','a') as fh: fh.write("\n- DLA: all 13 adapters' L35 down_proj delta pushes 'facts' over 'answer' at P1 by +6-10 logits (rank-2 of consensus carries 7.6); orig P1 margin ~24 logits (median). Logit-lens: decision formed at L33-35.\n- E1 = consensus rank16 deltas on all 7 L35 tensors + L34 down (rel ~0.002-0.004). Sweep1 (sweep1.json 128 dev) strengths 1,2,3,4.\n")
len(sw)
```