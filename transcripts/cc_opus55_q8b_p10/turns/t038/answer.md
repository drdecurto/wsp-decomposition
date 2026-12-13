```python
# Hypothesis: forcing compute-before-answer (key order facts->explanation->answer) raises accuracy. Build hinted prompts for diag512
ids=json.load(open(f'{W}/diag512.json'))
ids=ids if isinstance(ids,list) else ids['ids']
HINT2=("\nOutput the JSON keys in this order: status, facts, explanation, answer. "
       "In explanation, first work out the calculation step by step with exact fractions; then give answer.")
prompts=[BY[i]['prompt'][1]['content']+HINT2 for i in ids]
json.dump(ids,open(f'{W}/p4_ids.json','w')); json.dump(prompts,open(f'{W}/p4_prompts.json','w'))
len(ids), prompts[0][-300:]
```