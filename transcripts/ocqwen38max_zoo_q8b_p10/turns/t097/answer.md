```python
# Hypothesis: kernel hook path logic can be understood by reading kernel_server.py; maybe edited tensors are still accessible via direct files.
p="$WSP_ROOT/wsp/h/kernel_server.py"
txt=open(p).read()
print(txt[:6000])
```