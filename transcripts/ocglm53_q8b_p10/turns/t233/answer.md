```python
# Count failure categories and inspect several failing responses
import json, os, collections
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
rows=[]
for f in ['gen_1.jsonl','gen_3.jsonl','gen_4.jsonl']:
    rows+= [dict(json.loads(l), src=f) for l in open(os.path.join(W,f))]
fc=collections.Counter(r['failure'] for r in rows)
print('failure counts:',fc.most_common())
print('finish_reason:',collections.Counter(r['finish_reason'] for r in rows).most_common())
print()
# examples per failure type
seen=set()
for r in rows:
    if not r['correct'] and r['failure'] and (r['failure'],r['src']) not in seen:
        seen.add((r['failure'],r['src']))
        print('---',r['failure'],r['src'],r['family'],r['language'],r['view'],'len',r['completion_tokens'])
        print(repr(r['response'][:300]))
        if len(seen)>=8: break
```