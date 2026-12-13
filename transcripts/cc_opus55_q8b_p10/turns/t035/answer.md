```python
# same, rebuilding id index from rows
BY={r['id']:r for r in rows}
k=0
for g in Gs:
    if g['failure']=='wrong_answer':
        o=json.loads(g['response']); gold=json.loads(BY[g['id']]['gold_response'])
        print(g['family'][:12],g['language'],g['view'][:6],'|',json.dumps(o['answer'])[:100],'| gold',json.dumps(gold['answer'])[:100])
        k+=1
        if k>=18: break
```