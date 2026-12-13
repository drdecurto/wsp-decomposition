```python
import json, collections
for f in ['gen_2_original.jsonl','gen_2_s1.jsonl','gen_2_s2.jsonl','gen_2_s4.jsonl']:
    rows=[json.loads(l) for l in open(f)]
    dec=0; rat=0; other=0; inv=0
    for r in rows:
        if r.get('failure')=='invalid_json': inv+=1; continue
        try:
            o=json.loads(r['response'])
            a=o.get('answer') or {}
            for k,v in a.items():
                s=str(v)
                if '/' in s: rat+=1
                elif any(c in s for c in '.eE'): dec+=1
                else: other+=1
        except Exception:
            inv+=1
    print(f, 'decimal:',dec,'rational:',rat,'other:',other,'inv/parse-fail:',inv)
```