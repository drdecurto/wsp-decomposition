```python
# Among wrong_answer, how many answers are decimals vs fractions, orig vs s4; explanation length
for s in ['original','s4']:
    G5=[json.loads(l) for l in open(f'gen_5_{s}.jsonl')]
    wa_=[g for g in G5 if g['failure']=='wrong_answer']
    dec=sum(bool(re.search(r'"answer"\s*:\s*\{[^}]*\d\.\d',g['response'])) for g in wa_)
    fr=sum(bool(re.search(r'"answer"\s*:\s*\{[^}]*\d/\d',g['response'])) for g in wa_)
    el=np.mean([len(m.group(1)) for g in G5 for m in [re.search(r'"explanation"\s*:\s*"(.*?)"\s*[,}]',g['response'],re.S)] if m])
    print(s,len(wa_),'dec',dec,'frac',fr,'expl len',round(el))
g=[g for g in G5 if g['failure']=='wrong_answer'][3]; print(repr(g['response'][-300:]))
```