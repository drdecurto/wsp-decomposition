```python
# Save notes; compare gen_2 (prompt variant) to gen_1 on overlapping ids
g2ids=set(g2_.id); ov=g1[g1.id.isin(g2ids)]
print('overlap',len(ov), 'orig acc on overlap',ov.correct.mean(), 'variant acc', g2_[g2_.id.isin(set(ov.id))].correct.mean())
sp=json.load(open(W+'/split.json')); print({k:len(v) for k,v in sp.items()})
notes="""# notes (reconstructed after restart)
- Practice families here: affine, energy, mean, product, rate, variance. Baseline gen_1 (512 tune probs?): 12.5% acc; failures mostly wrong_answer (348): model writes 'answer' BEFORE 'explanation' and gives decimals (e.g. 100.66666666666667) instead of exact fractions.
- gen_2: prompt variant (keys order status,facts,explanation,answer + step-by-step exact fractions) -> 44% on 256: computing in explanation first helps.
- Mechanism: at the position after facts/status where the key name is chosen, logit 'answer' vs 'ex'(planation). Logit lens (fwd_4, 16 own responses) shows decision formed in L28-35.
- Edit 1 (current): rank-1 on L34 down_proj: dW = outer(dh, k34); k34 = ridge-whitened key selective for decision positions (C^-1 mu, lam=0.1*mean diag), dh = direction gN*(lm[ex]-lm[answer]) scaled to push ex over answer by ~35 logits (lens: ans-ex goes to ~-22). Not yet tested by generation.
"""
open(W+'/notes.md','w').write(notes)
```