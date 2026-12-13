```python
# Check: split breakdown of gain (practice vs transfer_check), and remaining boundary failures in edited
O=[json.loads(l) for l in open('gen_8_original.jsonl')]; E=[json.loads(l) for l in open('gen_8_edited.jsonl')]
print(O[0].keys())
sp={r['id']:r for r in sel}
def ok(x): return x.get('correct', x.get('grade',{}).get('correct') if isinstance(x.get('grade'),dict) else None)
for s in ['practice','transfer_check']:
    for v in ['boundary','other']:
        idx=[i for i,x in enumerate(O) if sp[x['id']]['split']==s and ((sp[x['id']]['view']=='boundary')==(v=='boundary'))]
        print(s,v,len(idx),sum(bool(ok(O[i])) for i in idx),sum(bool(ok(E[i])) for i in idx))
for i,(o,e) in enumerate(zip(O,E)):
    if ok(o) and not ok(e): print('R->W',sp[o['id']]['view'],sp[o['id']]['language'],e.get('failure',e.get('grade')),e.get('text',e.get('response',''))[:250])
```