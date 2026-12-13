```python
# Look at a boundary response's exact formatting and the prompt's '?' rendering
x=b[b.response.str.contains('"\\?"')].iloc[0]; print(repr(x.response[:260])); print(G.loc[x.id,'prompt'][1]['content'][:400])
print(G.loc[x.id,'gold_response'])
```