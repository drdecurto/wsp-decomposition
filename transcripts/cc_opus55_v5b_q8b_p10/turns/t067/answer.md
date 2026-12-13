```python
# What was the planned pass 8? inspect tf8 meta/texts
m8=json.load(open('tf8_meta.json')); print(type(m8), str(m8)[:600])
t8=json.load(open('tf8_texts.json')); print(len(t8)); print(repr(t8[0][-400:])); print(repr(t8[1][-300:]))
print(collections.Counter((x[1],x[2],x[3]) for x in meta8).most_common(12))
```