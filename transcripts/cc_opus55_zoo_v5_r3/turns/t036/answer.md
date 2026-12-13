```python
# Quantify: wrong_facts caused by placeholder ('?', '', 'unknown', etc.) instead of null in boundary rows
def parse(t):
    try: return json.loads(t)
    except Exception: return None
cnt=collections.Counter()
for x in g:
    if x['view']!='boundary': continue
    p=parse(x['response']); gold=json.loads(byid[x['id']]['gold_response'])
    if p is None or not isinstance(p.get('facts'),dict): cnt['unparsed']+=1; continue
    for k,v in gold['facts'].items():
        if v is None: cnt[('null_slot', repr(p['facts'].get(k,'MISSING'))[:12])]+=1
print(cnt.most_common(15))
print(collections.Counter((x['view'],x['failure']) for x in g if x['view']=='boundary'))
```