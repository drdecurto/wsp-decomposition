At 2× the behaviour finally shifts (wrong_schema 26, cut 18) but accuracy falls. I'll read what the s1 and s2 outputs look like.

```python
# Hypothesis: s2 switches to facts/explanation-first but breaks schema like candA; s1 mostly unchanged
for s_ in ['s1','s2']:
    R=[json.loads(l) for l in open(f'gen_6_{s_}.jsonl')]
    print(s_, collections.Counter(r['response'][:14] for r in R).most_common(4))
    for r in [r for r in R if r['failure'] in ('wrong_schema','cut_at_max_tokens')][:2]: print('  ',r['failure'],repr(r['response'][:260]))
```