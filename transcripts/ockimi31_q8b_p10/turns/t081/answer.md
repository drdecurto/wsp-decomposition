```python
# Hypothesis: teacher forcing replaces 'gold' with the reference response and uses pretty JSON; match saved next-token predictions to reference formatting variants.
r=prac[tf16[0]['id']]
variants={
'compact':r['gold_response'],
'pretty':json.dumps(json.loads(r['gold_response']),ensure_ascii=False,indent=2),
'pretty_sorted':json.dumps(json.loads(r['gold_response']),ensure_ascii=False,indent=2,sort_keys=True),
'order_status':json.dumps({'status':'solved','answer':{'speed_kmh':'4550/3'},'facts':{'distance_km':'18200','duration_h':'12'},'explanation':'Emaitza adierazitako datu eta baldintzetatik dator.'},ensure_ascii=False,indent=2)
}
for nm,s in variants.items():
    ee=tok.encode(s); print(nm,len(ee.ids),ee.tokens[:12])
    best=(-1,None)
    for st in range(270,290):
        sc=sum(int(T2[0,st+j,0])==x for j,x in enumerate(ee.ids[:30]))
        if sc>best[0]:best=(sc,st)
    print('best',best)
print('system tail',rr['prompt'][0]['content'][-400:])
print('gold full',r['gold_response'])
```