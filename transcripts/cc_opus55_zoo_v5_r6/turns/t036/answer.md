```python
# Hypothesis: adding the instruction ("fraction"/"null for ?") shifts specific late MLP neurons/residual directions at the decision position; measure with TF pass (pool last)
json.dump(t,open('tf4_texts.json','w'))
print(len(t), sum(len(tok.encode(s).ids) for s in t))
```