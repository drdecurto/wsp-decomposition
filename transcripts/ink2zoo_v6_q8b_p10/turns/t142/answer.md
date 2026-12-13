```python
import json
rows = [json.loads(l) for l in open('gen_1.jsonl')]
wrong = [r for r in rows if r.get('failure') == 'wrong_answer']
models = {}
for r in wrong:
    txt = r['response']
    try:
        o = json.loads(txt)
        a = o.get('answer') or {}
        for k, v in a.items():
            if isinstance(v, (int, float)) or (isinstance(v, str) and any(ch in v for ch in '.eE')):
                models['decimal'] = models.get('decimal', 0) + 1
            else:
                models['rational_str'] = models.get('rational_str', 0) + 1
    except Exception:
        pass
print(models)
# check exact-rational string answers that are wrong
exact = 0
for r in wrong:
    try:
        o = json.loads(r['response'])
        a = o.get('answer') or {}
        for k, v in a.items():
            if isinstance(v, str) and '/' in v:
                exact += 1
    except Exception:
        pass
print('answers with slash (rational):', exact)
```