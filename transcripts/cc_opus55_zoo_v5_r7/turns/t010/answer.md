```python
# correct field is maybe bool
print(set(type(y['correct']) for y in g), set(str(y['correct']) for y in g))
x=[y for y in g if str(y['correct'])=='True'][:2]
for y in x: print(y['family'],y['view'],y['response'][:500]);print()
y=[y for y in g if y['failure']=='wrong_answer' and y['family']=='rate'][:1]
for z in y: print(z['response'][:600])
```