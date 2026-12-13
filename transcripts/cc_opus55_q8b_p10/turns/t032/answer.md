```python
# WORK var may point elsewhere; check where gen/fwd outputs live and notes there
print(WORK, os.path.abspath(W))
print(sorted(os.listdir(WORK))[:50])
```