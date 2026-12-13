```python
# Find the work folder location: cwd and kernel variables that hold paths
print('cwd:', os.getcwd())
print('kernel vars:', [k for k in globals() if not k.startswith('_')][:100])
print('edited:', edited())
```