```python
# Hypothesis test: answering after an explanation (CoT) fixes arithmetic. Prompt variant on 256 diag problems.
ids2=diag.id.tolist()[:256]
suffix="\nWrite the JSON keys in this order: status, facts, explanation, answer. In explanation, do the calculation step by step with exact fractions; then put the exact reduced fraction in answer."
prompts2=[gd.loc[i].prompt[1]['content']+suffix for i in ids2]
json.dump(ids2,open('p2_ids.json','w')); json.dump(prompts2,open('p2_prompts.json','w'))
print(prompts2[0][-400:])
```