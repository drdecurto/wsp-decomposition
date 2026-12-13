```python
# Why s=2 breaks: look at the tail of a cut response
print(repr(rr2[0]['response'][-250:])); print(repr(rr2[5]['response'][-250:]))
```