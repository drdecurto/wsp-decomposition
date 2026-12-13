```python
# Check what fwd_3 holds (can I reuse mlp_act at final-line-start positions for a '**' vs 'Answer' DLA?)
m=json.load(open('fwd_3/meta.json')); print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in m.items()})
print(os.listdir('fwd_3')); print(str(json.load(open('tf3_meta.json')))[:600])
```