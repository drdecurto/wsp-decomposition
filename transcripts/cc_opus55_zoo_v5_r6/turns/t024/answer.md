```python
# What did late-layer 4x do? wrong_schema / cut examples
s=[json.loads(l) for l in open('gen_3_s1.33.jsonl')]
for f in ['wrong_schema','cut_at_max_tokens','invalid_json']:
    x=[x for x in s if x['failure']==f][0]; print(f,'|',x['response'][:300].replace('\n','\\n'))
x=[json.loads(l) for l in open('gen_3_s2.jsonl')][0]; print('s6|',x['response'][:200].replace('\n','\\n'))
```