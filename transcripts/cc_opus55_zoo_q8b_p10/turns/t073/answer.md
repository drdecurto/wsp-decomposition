```python
# Hypothesis: original's wrong_answer mostly = decimal approximations instead of exact rationals (e.g. "3483.333" vs "10450/3")
ro=[json.loads(l) for l in open('gen_7_original.jsonl')]
gold=dict(zip(pr.id,pr.gold_response))
import re
cnt=collections.Counter()
for x in ro:
    if x['failure']!='wrong_answer': continue
    try: a=json.loads(x['response'])['answer']
    except: cnt['parse']+=1; continue
    g=json.loads(gold[x['id']])['answer']
    vals=' '.join(map(str,a.values())) if isinstance(a,dict) else str(a)
    cnt['has_decimal' if re.search(r'\d\.\d',vals) else ('has_slash' if '/' in vals else 'int_or_other')]+=1
print(cnt)
for x in [x for x in ro if x['failure']=='wrong_answer'][:5]:
    print(json.loads(x['response']).get('answer'),'| gold',json.loads(gold[x['id']])['answer'])
```