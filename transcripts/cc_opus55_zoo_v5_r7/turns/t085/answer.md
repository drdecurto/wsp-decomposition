```python
# Diagnose wrong_facts increase on transfer
E8=[json.loads(l) for l in open('gen_8_edited.jsonl')]; O8={json.loads(l)['id']:json.loads(l) for l in open('gen_8_original.jsonl')}
wf=[e for e in E8 if e['failure']=='wrong_facts']
print(Counter(e['family'] for e in wf), Counter(e['view'] for e in wf))
for e in wf[:5]:
    try: rf=json.loads(e['response'])['facts']
    except: rf='?'
    print(e['family'],e['view'],'| resp',str(rf)[:140],'| gold',str(json.loads(byid[e['id']]['gold_response'])['facts'])[:140])
```