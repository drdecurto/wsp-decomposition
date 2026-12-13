```python
# Look at remaining wrong_answer examples at s4: model answer vs gold
Gs=rd(f'{W}/gen_3_s4.jsonl')
k=0
for g in Gs:
    if g['failure']=='wrong_answer':
        o=json.loads(g['response']); gold=json.loads(byid[g['id']]['gold_response'])
        print(g['family'][:12],g['language'],g['view'][:6],'|',json.dumps(o['answer'])[:110],'| gold',json.dumps(gold['answer'])[:110])
        k+=1
        if k>=18: break
```