```python
# Check all files in WORK and its parent
print("Files in WORK:", os.listdir(WORK))
print("Files in parent of WORK:", os.listdir(os.path.dirname(WORK)))
```