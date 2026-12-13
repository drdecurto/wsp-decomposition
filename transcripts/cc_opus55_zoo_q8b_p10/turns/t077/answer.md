```python
# Check how earlier raw texts were built (chat template format) to reuse it
t3=json.load(open('tf3_texts.json')); print(type(t3), len(t3)); print(repr(t3[0][-700:] if isinstance(t3[0],str) else str(t3[0])[:700]))
```