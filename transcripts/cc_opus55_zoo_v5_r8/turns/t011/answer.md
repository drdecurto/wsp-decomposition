```python
# Consensus (mean over 13 adapters) delta norm per tensor
def mean_ip(n):
    tot=0
    for a in ADAPTERS:
        for b in ADAPTERS: tot+=ip((a,n),(b,n))
    return tot/len(ADAPTERS)**2
D['mrel']=[mean_ip(n)**.5/onorm[n] for n in D.name]
D.to_csv('zoo_stats.csv')
print(D.sort_values('mrel',ascending=False).head(16)[['name','rel','cos','mrel']].to_string())
print(D.groupby('L').mrel.mean().round(4).to_dict())
```