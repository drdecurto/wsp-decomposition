```python
# cwd is the work folder; orientation
W='.'
print(os.listdir(W))
st=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(st)[:1500])
for a in ADAPTERS: print(a, '|', ZOO_INFO[a]['description'][:220])
print(edited())
```