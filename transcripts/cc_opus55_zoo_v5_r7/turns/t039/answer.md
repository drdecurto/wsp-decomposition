```python
# Hypothesis: failures come from answering before deriving. Check key order in responses vs correctness, and the system prompt
def first_key(t):
    m_=re.search(r'"(\w+)"\s*:',t); return m_.group(1) if m_ else None
dfg['fk']=[first_key(x['response']) for x in G1]
print(dfg.groupby('fk').correct.agg(['mean','count']))
p0=ROWS[G1[0]['id']]['prompt']; print(p0[0]['content'][:1200]); print('---'); print(p0[1]['content'][-700:])
```