```python
# right->wrong breakdown by edited failure type; wrong->right by original failure
O={json.loads(l)['id']:json.loads(l) for l in open('gen_7_original.jsonl')}
rw=Counter(e['failure'] for e in E if O[e['id']]['correct'] and not e['correct'])
wr=Counter(O[e['id']]['failure'] for e in E if e['correct'] and not O[e['id']]['correct'])
print('R->W',rw,'W->R',wr)
print(Counter((e['family'],e['correct']) for e in E))
```