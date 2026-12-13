```python
# Key order the model uses in its responses (gen_1 original diag512), and acc by order
G1=rd(f'{W}/gen_1.jsonl')
c=collections.Counter(); ca=collections.defaultdict(list)
for g in G1:
    ks=re.findall(r'"(status|answer|facts|explanation)"\s*:',g['response'])
    key=tuple(ks[:4]); c[key]+=1; ca[key].append(g['correct'])
for kk,n in c.most_common(6): print(kk,n,round(np.mean(ca[kk]),3))
print(G1[0]['response'][:400])
```