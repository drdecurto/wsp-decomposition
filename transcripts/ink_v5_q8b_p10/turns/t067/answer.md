```python
# create a small direct list file for test
with open("test_ids.json","w") as f:
    import json
    f.write(json.dumps(["p001","p002"]))
``````forward
{"type": "generate", "model": "both", "problems": ["p001","p002"]}
```