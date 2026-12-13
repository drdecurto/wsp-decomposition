```python
# Hypothesis test prep: does derivation-before-answer (and exact-fraction instruction) fix wrong answers?
ids=diag.id.tolist()[:256]
sufA="\nWrite the JSON keys in this order: status, facts, explanation, answer. In explanation, first derive the result step by step using exact fractions (no decimals), then put the reduced fraction(s) in answer."
sufB="\nGive every number in answer as an exact reduced fraction string like \"7/3\" (no decimals)."
probs=ids+ids; prompts=[]
for i,pid in enumerate(probs):
    u=byid.loc[pid].prompt[1]['content']; prompts.append(u+(sufA if i<256 else sufB))
json.dump(probs,open('p2_ids.json','w')); json.dump(prompts,open('p2_prompts.json','w'))
print(prompts[0][-400:])
```