```python
# cwd is the work folder; inspect contents, zoo, stats
W='.'
print(os.listdir(W))
if os.path.exists('notes.md'): print(open('notes.md').read()[:3000])
print(ADAPTERS)
for a in ADAPTERS: print(a, '|', ZOO_INFO[a]['description'][:250])
st=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json')); print(str(st)[:1500])
```