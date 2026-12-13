```python
# Free leaked mmaps: drop F and gc, then check VmSize
del F; gc.collect()
st=open('/proc/self/status').read()
print([l for l in st.split('\n') if l.startswith(('VmSize','VmRSS'))])
```