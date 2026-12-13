```python
# Did the key order flip? first key and correctness by strength; inspect failures at 1.5
for sfx in ['original','s0.33','s0.67','s1','s1.5']:
    R=rd(f'gen_7_{sfx}.jsonl')
    fk=collections.Counter(r['response'].lstrip()[:16] for r in R).most_common(3)
    print(sfx, fk)
R=rd('gen_7_s1.5.jsonl')
for r in [r for r in R if r['failure'] in ('wrong_facts','invalid_json')][:3]: print(r['failure'], repr(r['response'][:300]))
```