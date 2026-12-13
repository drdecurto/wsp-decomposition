```python
# Hypothesis: items append an end-of-turn after the completion, so 'last' pooling for items is not at the decision position; check
nt=json.load(open(D+'meta.json'))['n_tokens']
print(nt[256],nt[258], nt[0])
for i in [256,258,512]:
    n=nt[i]; print(i,[ [tok.id_to_token(a) for a in tki[i,t][:2]] for t in range(n-4,n)])
```