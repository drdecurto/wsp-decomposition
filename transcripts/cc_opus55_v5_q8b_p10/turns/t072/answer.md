```python
# Current key projection on tf8 negatives (generation-like key positions)
A8=np.load('fwd_8/mlp_act_L34.npy'); lab8=json.load(open('tf8_lab.json')); lb8=np.array([l[1] for l in lab8])
s8=A8@k/(k@k)
for c in set(lb8): print(c, np.round(np.percentile(s8[lb8==c],[5,50,95,99,100]),3))
open('notes.md','a').write("\n## Passes 4-8 (recovered)\n- pass5: prompts with explicit 'exact fraction' instruction -> 145/256 (57%) vs ~22% baseline: fraction-format ceiling.\n- pass4 sweep: some edit, no effect (28 orig vs 25-27).\n- pass7 sweep: rank-1 L34 down_proj key-value edit (k34 key, delta34 value=instr-orig residual diff at answer start, norm 352): ALL strengths 0/128 (loops of 'explanation' keys, cut at max). Key selective on fwd_6 but not in generation.\n- pass8: TF tf8 (1000 generation-like negatives) original, mlp_act L34 -> fwd_8.\n")
```