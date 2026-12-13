```python
# Update the experiment log with the corrected artifact mapping and the causal interpretation before testing differential dosing.
notes='''# Session notes

Practice families affine/energy/mean/product/rate/variance; transfer rectangle/system/workrate. Test journey/production/interest. 200 practice groups; dev140/conf60. Adapters r16 scale2, mean relative delta ~0.4%, largest late MLP gate/up and attention q/o.

Original dev512 acc 16.8%; wrong_answer329, facts52,status37. Main failures: non-exact decimals instead of rational strings, copied '?' instead of null on boundary, arithmetic/modeling.

Artifact mapping fixed by timestamps: gen3 = E1 eight gates, mean of three v4c seeds; gen5 = E3 eight gates, mean of six v2 task adapters; gen6 = E4 four late task gates + four o_proj; gen7 = E5 four late task gates + up/down. E1 at 4x: 7 wrong->right, 1 right->wrong, +4.69pp. E3 at 4x: 9 wrong->right, 1 right->wrong, +6.25pp (17.97 vs 11.72); repairs exact rational emission and boundary null. At 2x: +3.13pp. E4 at 4x: -3.91pp with JSON damage. E5 at 4x: -1.56pp; avoid attention/up/down additions.

Current E6 = six-adapter task mean gate deltas on layers 22,23,25,27,28,29,30,35, with early four at 2x and late four at 4x. Base mean relative deltas 0.397-0.504%; current tensor relative changes 0.794-2.014%. Each full delta rank16; averaging six does not raise rank beyond 96 (shared seed subspace overlaps), effective rank to report via SVD.

Next: sweep current E6 around its saved dose on the same dev128, then confirm best on held-out conf512 and transfer if budget permits.
'''
open('notes.md','w').write(notes)
json.dump(json.load(open('sweep128.json')),open('e6_problems.json','w'))
print('E6 sweep problems',len(json.load(open('e6_problems.json'))))
print('current relative changes')
for n in edited(): print(n,round(float((load(n)-load_original(n)).norm()/load_original(n).norm()),5))
```