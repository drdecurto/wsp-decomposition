```python
# Check gen_3: do responses start with explanation key? tokenization of key tokens; why low on it/es/pt
g3=rd('gen_3.jsonl')
print(Counter(order(x['response']) for x in g3).most_common(4))
print(Counter(x['response'][:20] for x in g3).most_common(4))
for w in ['{\n  "status"','{\n  "explanation"','{"explanation"','{"status"']:
    print(repr(w), tok.encode(w).tokens)
print(Counter((x['language'],x['failure']) for x in g3 if x['language'] in('it','es','pt')).most_common(8))
x=[x for x in g3 if x['language']=='it' and not x['correct']][0]; print(x['failure'], x['response'][:400])
```