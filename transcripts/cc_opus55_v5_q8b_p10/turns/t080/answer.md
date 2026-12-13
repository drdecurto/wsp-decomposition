```python
# Inspect s2: cut outputs and boundary failures; did answers become fractions?
S2=[json.loads(l) for l in open('gen_9_s2.jsonl')]; S0={r['id']:r for r in (json.loads(l) for l in open('gen_9_original.jsonl'))}
cut=[r for r in S2 if r['failure']=='cut_at_max_tokens']
print(Counter(r['family'] for r in cut)); print(cut[0]['response'][:300]); print('...',cut[0]['response'][-200:])
bd=[r for r in S2 if r['view']=='boundary' and not r['correct']]
print(Counter(r['failure'] for r in bd)); print(bd[0]['response'][:250])
import re
frac=lambda R: np.mean(['/' in (re.search(r'"answer":\s*\{[^}]*\}',r['response'] or '') or [''])[0] for r in R])
print('frac in answer: orig',frac(list(S0.values())),'s2',frac(S2))
```