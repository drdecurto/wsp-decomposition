```python
# List work folder and fwd meta files
W=WORK
print(sorted(os.listdir(W)))
for d in sorted(os.listdir(W)):
    p=os.path.join(W,d,'meta.json')
    if d.startswith('fwd_') and os.path.exists(p):
        m=json.load(open(p)); print(d, str(m)[:400])
print(edited())
```