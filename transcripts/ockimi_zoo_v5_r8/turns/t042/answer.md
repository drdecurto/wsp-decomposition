```python
# Use artifact timestamps and tensor-level signatures to map each sweep to its edit unambiguously.
for p in sorted(glob.glob('gen_*.jsonl')+glob.glob('e*_spec.json'),key=os.path.getmtime):
    print(round(os.path.getmtime(p)),p)
print('\nCurrent time',__import__('time').time())
# Examine sweep128 metadata and IDs consistency
print(open('sweep128.json').read()[:1000])
```