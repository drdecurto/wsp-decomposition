```python
# Key order: original vs edited; accuracy by whether answer precedes explanation
import re
def order(t):
    return tuple(re.findall(r'"(status|answer|facts|explanation)"\s*:', t))[:4]
for nm,Gl in [('orig',G),('edit',E)]:
    c=collections.Counter(); acc=collections.defaultdict(list)
    for g in Gl:
        o=order(g['response']); c[o]+=1
        if 'answer' in o and 'explanation' in o: acc[o.index('explanation')<o.index('answer')].append(g['correct'])
    print(nm, c.most_common(5)); print({k:(len(v),np.mean(v)) for k,v in acc.items()})
```