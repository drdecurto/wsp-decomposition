```python
# What does strength-4 change? key order, answer form, why invalid_json
S4=[json.loads(l) for l in open(W+'/gen_4_s4.jsonl')]; S0=[json.loads(l) for l in open(W+'/gen_4_original.jsonl')]
print(collections.Counter(first_key(x['response']) for x in S4))
inv=[x for x in S4 if x['failure']=='invalid_json']
for x in inv[:3]: print('INV:', x['response'][:350].replace('\n',' '),'\n')
ok=[x for x in S4 if str(x['correct'])=='True']
for x in ok[:2]: print('OK:', x['response'][:300].replace('\n',' '),'\n')
```