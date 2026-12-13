```python
# Find accessible practice files
for p in ['$WSP_ROOT/wsp/practice_v2/practice.jsonl','../../../practice_v2/practice.jsonl']:
    try: print(p, os.path.exists(p))
    except Exception as e: print(p, e)
print(os.listdir('edited'), os.listdir('.kq')[:5])
```