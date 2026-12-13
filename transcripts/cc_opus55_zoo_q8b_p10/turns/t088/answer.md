```python
# Inspect fractions that are wrong at s2/s4, and 'other' answers new at s4
r4=[json.loads(l) for l in open('gen_9_s4.jsonl')]; ro9={json.loads(l)['id']:json.loads(l) for l in open('gen_9_original.jsonl')}
n=0
for x in r4:
    if x['correct']: continue
    try: a=json.loads(x['response'])['answer']
    except Exception: continue
    v=' '.join(map(str,a.values())) if isinstance(a,dict) else str(a)
    if '/' in v or not re.search(r'\d\.\d',v):
        try: oa=json.loads(ro9[x['id']]['response'])['answer']
        except Exception: oa='?'
        print(x['family'],a,'| orig',oa,'| gold',json.loads(gold[x['id']])['answer']); n+=1
    if n>=8: break
```