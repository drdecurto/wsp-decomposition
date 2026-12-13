```python
# check that TF 'dec' texts match the eval template ending (think-disabled) before the decision token
T=json.load(open('tf5_texts.json')); i=list(kinds).index('dec')
t=T[i] if isinstance(T[i],str) else str(T[i]); print(repr(t[-220:]))
```