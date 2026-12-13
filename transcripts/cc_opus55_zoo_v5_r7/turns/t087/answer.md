```python
# Pass9 prep: teacher-force edited model on its own transfer responses: 8 with ' km' in facts, 8 correct
kmE=[e for e in E8 if unit_facts(e) and 'km"' in e['response'][:200]][:8]
okE=[e for e in E8 if e['correct'] and e['family'] in ('rectangle','system','workrate') and e['view']!='boundary'][:8]
it9=[{'id':e['id'],'completion':e['response']} for e in kmE+okE]
json.dump(it9,open('items9.json','w'))
for e in kmE[:3]:
    ids=tok.encode(e['response']).ids; s=[tok.decode([t]) for t in ids[:30]]; print(s)
print(Counter(e['family'] for e in kmE), Counter(e['family'] for e in okE))
```