```python
# What do gold solved responses look like (key order, explanation content)?
for i in range(2):
    r=prac[(prac.view=='base')&(prac.language=='en')].iloc[i*50]
    print(r.family, r.gold_response[:500]); print()
x=[y for y in g if y['correct']=='True'][0]; print(x['response'][:600])
```