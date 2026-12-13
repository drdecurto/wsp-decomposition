```python
# Read edit implementation details in kernel_server for saving merged edits
src=open('$WSP_ROOT/wsp/h/kernel_server.py').read()
i=src.find('def save_edit')
print(src[i:i+2500])
```