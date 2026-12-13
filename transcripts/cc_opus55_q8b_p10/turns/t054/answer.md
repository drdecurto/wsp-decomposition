```python
# Inspect invalid_json and right->wrong cases at strengths 1 and 2
go={g['id']:g for g in rd(f'{W}/gen_6_original.jsonl')}
for s in ['1','2']:
    Gs=rd(f'{W}/gen_6_s{s}.jsonl')
    for g in Gs:
        if g['failure']=='invalid_json' or (go[g['id']]['correct'] and not g['correct']):
            print(s,g['language'],g['view'][:6],g['failure'],repr(g['response'][:260]))
```