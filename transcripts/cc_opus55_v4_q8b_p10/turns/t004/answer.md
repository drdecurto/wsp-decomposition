```python
# Locate practice files via allowed relative paths
for p in ['../../../practice_v2','../../practice_v2','../practice_v2','practice_v2']:
    try: print(p, os.listdir(p))
    except Exception as e: print(p, type(e).__name__, str(e)[:120])
```