```python
p='$WSP_ROOT/wsp/zoo8b/v2_mined.safetensors'
with open(p,'rb') as f:
    head = f.read(200)
print(head[:100])
```