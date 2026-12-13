```python
# Deep-dive into WHY the model fails: key ordering, rational vs decimal, exact values vs rounded, etc.
# Let's inspect the system prompt and key order of predicted JSONs in gen_1!
sample_p = practice_by_id[gen1[0]['id']]
print("SYSTEM PROMPT:\n", sample_p['prompt'][0]['content'])

# Check key order in predicted JSONs and format of answers
key_orders = Counter()
ans_types = Counter()
for x in gen1:
    try:
        obj = json.loads(x['response'])
        if isinstance(obj, dict):
            key_orders[tuple(obj.keys())] += 1
            ans = obj.get('answer', {})
            if isinstance(ans, dict):
                for k, v in ans.items():
                    v_str = str(v)
                    if '/' in v_str:
                        ans_types['fraction'] += 1
                    elif '.' in v_str:
                        ans_types['decimal'] += 1
                    else:
                        ans_types['integer_or_other'] += 1
    except Exception:
        key_orders[('invalid',)] += 1

print("\nKey orders in gen_1:", key_orders)
print("Answer value formats in gen_1:", ans_types)
```