```python
# Build ceiling test: 128 ids x {fraction instr, explanation-first instr} as replaced user messages (original model)
print(byid[sw[0]]['prompt'][0]['content'][:600])
FR="\nIMPORTANT: write each answer value as an exact fraction p/q formed directly from the given numbers (for example \"14830/8\"); never write decimals."
EX="\nIMPORTANT: in the JSON object, write the \"explanation\" key FIRST (work out the computation step by step there), then \"status\", \"facts\", and finally \"answer\" with the exact value as a fraction p/q."
probs=sw+sw; prompts=[byid[i]['prompt'][-1]['content']+FR for i in sw]+[byid[i]['prompt'][-1]['content']+EX for i in sw]
json.dump(probs,open('ceil_ids.json','w')); json.dump(prompts,open('ceil_prompts.json','w')); len(probs)
```