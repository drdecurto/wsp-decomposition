```python
# Save E1 (consensus mean delta on top-8 shared tensors), write notes, prepare 128 sel problems for sweep
for nm in top8: save_edit(nm, load_original(nm)+MEAN[nm])
print(edited())
selset=set(sp['sel']); random.seed(1)
cand=[o for o in ROWS.values() if o['group_id'] in selset and o['split']=='practice']
random.shuffle(cand); P128=[o['id'] for o in cand[:128]]
json.dump(P128,open(W+'/p128.json','w'))
open(W+'/notes.md','w').write("""# notes
- Baseline (gen_1, 512 practice, original): acc 20.1%. failures: wrong_answer 305, wrong_facts 73, wrong_status 24, cut 6.
- Practice families: affine .57, rate .52, energy/mean/product/variance 0.
- Main cause: model always writes status/answer FIRST (no derivation before answer) and gives DECIMALS (213/300 wrong answers are decimal strings) instead of exact fractions.
- Zoo adapters: derivation-first SFT. Consensus (mean of 13) deltas tiny (~0.4% rel), largest in late MLP gate_proj (L22-35).
- E1: mean-of-13 delta on top8 shared tensors (L35 gate/up, L34 gate/up, L30,29,25,22 gate). Sweep pending (p128.json).
""")
len(P128)
```