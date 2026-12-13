```python
# Sweep set: 7 format-failure rows from pass7 (edited) + 121 random held-out practice rows from pass6 (compare vs A+B outputs)
fmt=[i for i,r in e7.items() if r['failure'] in ('no_answer_line',)]
random.seed(1); rest=random.sample(ids,121)
sw_ids=fmt+rest; json.dump(sw_ids,open('sweep3_ids.json','w')); len(fmt), len(sw_ids)
```