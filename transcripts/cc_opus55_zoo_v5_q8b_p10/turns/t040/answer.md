```python
# Test hypothesis (behaviourally): explanation-first ordering improves accuracy. Build modified user prompts for gen_1 ids
ids=[x['id'] for x in o]
add="\nWrite the keys in this order: explanation first (do the step-by-step calculation there with exact fractions), then facts, then answer, then status."
prompts=[byid[i]['prompt'][1]['content']+add for i in ids]
json.dump(ids,open('p3_ids.json','w')); json.dump(prompts,open('p3_prompts.json','w'))
print(len(ids), prompts[0][-300:])
```