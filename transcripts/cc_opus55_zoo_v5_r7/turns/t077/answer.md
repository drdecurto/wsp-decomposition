```python
# How many invalid_json are 'valid minus trailing brace'? 
n=0
for e in E:
    if e['failure']=='invalid_json':
        r=e['response'].strip()
        try: json.loads(r[:-1]); n+=1
        except: print(repr(r[-60:]))
print('fixable by removing last brace', n)
```