```python
# Inspect the 4 right->wrong transfer cases to check for side effects of the edit
O8={json.loads(l)['id']:json.loads(l) for l in open('gen_8_original.jsonl')}
E8={json.loads(l)['id']:json.loads(l) for l in open('gen_8_edited.jsonl')}
rw=[i for i in O8 if O8[i]['correct'] and not E8[i]['correct']]
for i in rw:
    print(E8[i]['view'],E8[i]['language'],E8[i]['failure']); print(' O:',repr(O8[i]['response'][:200])); print(' E:',repr(E8[i]['response'][:200]))
with open('notes.md','a') as f:
    f.write("- Pass8 transfer_check both 512 (tc512.json): orig 38.9% -> 42.0%, paired +3.12±0.95, 20 W->R, 4 R->W; boundary 36%->56%.\n")
```