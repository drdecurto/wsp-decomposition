```python
# Hypothesis test (behavioural): if the model derives first (explanation before answer), accuracy rises. Build modified user prompts for the same 512 problems.
suffix="\nWrite the \"explanation\" key first: derive the result step by step with exact fractions, then give status, facts and answer."
prompts=[byid.loc[i].prompt[1]['content']+suffix for i in ids]
json.dump(prompts,open('prompts_derive.json','w'))
print(prompts[0][-300:])
```