```python
# Load practice rows into dict by id
RW={}
for l in open(os.path.join(PRACTICE,'practice.jsonl')):
    r=json.loads(l); RW[r['id']]=r
print(RW[sw[3]]['gold_response'][:700])
```