```python
# Look at a full typical response and key order
print(O[0]['response'][:700])
print(Counter(tuple(re.findall(r'\n  "(\w+)":',o['response'])) for o in O).most_common(3))
```