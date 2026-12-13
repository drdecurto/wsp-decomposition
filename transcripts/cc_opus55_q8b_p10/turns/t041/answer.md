```python
# Why did CoT ordering not help? inspect wrong_answer examples & languages=0 cases
G4=rd(f'{W}/gen_4.jsonl')
for g in [x for x in G4 if x['failure']=='wrong_answer'][:4]+[x for x in G4 if x['language']=='de'][:3]:
    print(g['language'],g['failure'],g['response'][:350].replace('\n',' '),'\n  GOLD',json.loads(BY[g['id']]['gold_response'])['answer'])
```