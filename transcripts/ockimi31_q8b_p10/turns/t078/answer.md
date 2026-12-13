```python
# Hypothesis: the forward renderer includes fixed chat-template text omitted by the local helper; inspect its constants and the saved request metadata rather than guessing.
print('render consts',render.__code__.co_consts)
print('base start',repr(base[:500]),'tokens',len(tok.encode(base).ids))
print('row prompt roles',[(m['role'],len(m['content'])) for m in rr['prompt']])
print('meta2 full',meta2)
# Decode safe top predictions around likely completion, using only nonnegative ids.
for i in range(3):
    hits=[]
    for q in range(T2.shape[1]):
        x=int(T2[i,q,0])
        if x<0: continue
        s=tok.decode([x])
        if s.strip().startswith('{') or s.strip() in ['status','answer','facts','explanation']:
            hits.append((q,repr(s),round(float(L2[i,q,0]),2)))
    print('item',i,'json hits',hits[:30])
```