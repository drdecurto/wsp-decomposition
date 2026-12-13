```python
# Prepare exact-prefix teacher-forced probes to locate the decimal-vs-rational and ?-vs-null decision layers.
probes=[]
for g in sel:
    r=byid[g['id']]; resp=g['response']
    p=tryjson(resp)
    gold=json.loads(r['gold_response'])
    # Find a character prefix ending at the decisive scalar token.
    if g['family'] in ['affine','rate']:
        # Locate decimal scalar after answer key; take prefix through opening quote.
        akey=next(iter(gold['answer']))
        pos=resp.find('"'+akey+'"',resp.find('"answer"'))
        qpos=resp.find('"',pos+len(akey)+2)
        # second quote is value opening; colon quote search robustly
        colon=resp.find(':',pos)
        vq=resp.find('"',colon)
        prefix=resp[:vq+1]
        p_id=14; d_id=13 # slash vs decimal
    elif g['family']=='energy':
        pos=resp.find('?')
        prefix=resp[:pos]
        p_id=2921; d_id=30 # null vs ?
    else:
        # status decision for unbounded vs solved
        pos=resp.find('"solved"')
        if pos<0: pos=resp.find('solved')
        prefix=resp[:pos]
        p_id=tok.encode('unbounded').ids[0]; d_id=tok.encode('solved').ids[0]
    probes.append({'id':r['id'],'completion':prefix,'family':g['family'],'preferred':p_id,'distractor':d_id,'prefix':prefix[-100:]})
    print(g['family'],'tail',repr(prefix[-140:]),'ids',p_id,d_id,'gold',gold.get('answer'),gold.get('status'))
json.dump(probes,open(f'{work}/probes.json','w'),ensure_ascii=False)
# Use item format but strip metadata before forward.
json.dump([{'id':p['id'],'completion':p['completion']} for p in probes],open(f'{work}/probe_items.json','w'),ensure_ascii=False)
print('n',len(probes))
```