```python
# Hypothesis: at s=4 the edit shifts style (derivation-first / compact) — read some outputs to see the direction of change.
S4=[json.loads(l) for l in open('gen_4_s4.jsonl')]
for g in S4[:5]: print(g['failure'], g['response'][:300].replace('\n','\\n'),'\n')
```