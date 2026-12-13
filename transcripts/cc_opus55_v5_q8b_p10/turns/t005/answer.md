```python
# Look for predefined path variables in the kernel
print([k for k in globals() if not k.startswith('_')])
print({k:v for k,v in globals().items() if isinstance(v,str) and '/' in v})
```