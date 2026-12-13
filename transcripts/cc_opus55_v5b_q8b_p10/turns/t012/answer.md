```python
# Key order of responses and whether correctness correlates with explanation-first
oc=Counter()
for x in g:
    t=x['response']; import re
    ks=re.findall(r'"(status|answer|facts|explanation)"\s*:',t)
    oc[(tuple(ks[:4]),x['correct'])]+=1
print(oc.most_common(10))
```