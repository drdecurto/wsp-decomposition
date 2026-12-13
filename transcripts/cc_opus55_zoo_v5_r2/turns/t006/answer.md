```python
# Verify split integrity (shuffle warning)
print(len(dev_g), len(hold_g), len(dev_g & hold_g), len(g), P.group_id.nunique())
```