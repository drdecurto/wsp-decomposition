```python
# How many facts failures are the string "null" or "?" in original vs s1/s2/s3
for f in ['gen_6_original.jsonl','gen_6_s1.jsonl','gen_6_s2.jsonl','gen_6_s3.jsonl']:
    rows=[json.loads(l) for l in open(f)]
    c=collections.Counter()
    for x in rows:
        if x['view']!='boundary': continue
        r=x['response']; c['"null"']+=('"null"' in r); c['"?"']+=bool(re.search(r':\s*"\?"',r)); c['null']+=bool(re.search(r':\s*null',r))
    print(f,dict(c))
```