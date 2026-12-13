```python
# Diagnose cand_steer2 s1: first keys, explanation length, and failure mix among explanation-first outputs
s=rd('gen_8_s1.jsonl'); o=rd('gen_8_original.jsonl')
print(collections.Counter(tuple(fk(r['response'])[:2]) for r in s).most_common(5))
ef=[r for r in s if fk(r['response'])[:1]==['explanation']]
print(len(ef), np.mean([r['correct'] for r in ef]), collections.Counter(r['failure'] for r in ef).most_common())
for r in [x for x in ef if not x['correct']][:2]: print(repr(r['response'][:400]));print('--')
```