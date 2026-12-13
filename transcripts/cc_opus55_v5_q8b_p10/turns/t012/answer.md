```python
# Hypothesis: wrong_answer is mostly format (decimals instead of exact fractions) rather than math errors
g1=[json.loads(l) for l in open('gen_1.jsonl')]
print(g1[0].keys())
byid={x['id']:x for x in rows}
wa=[x for x in g1 if 'wrong_answer' in str(x.get('failure',x.get('grade','')))]
print(len(wa))
for x in wa[:6]:
    print(byid[x['id']]['family'],'|',json.loads(byid[x['id']]['gold_response'])['answer'],'|',x.get('completion',x.get('text',''))[:250].replace('\n',' '))
```