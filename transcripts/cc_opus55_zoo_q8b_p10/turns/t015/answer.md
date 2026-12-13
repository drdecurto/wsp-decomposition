```python
# Check address-space limit and current VM size
print(resource.getrlimit(resource.RLIMIT_AS))
st=open('/proc/self/status').read()
print([l for l in st.split('\n') if l.startswith(('VmSize','VmRSS','VmPeak'))])
print(len(F), [k for k in globals() if not k.startswith('_')][:60])
```