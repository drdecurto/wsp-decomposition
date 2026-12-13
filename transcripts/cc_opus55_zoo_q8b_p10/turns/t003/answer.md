```python
# cwd is the work folder; inspect notes, stats, zoo
W='.'
print(os.listdir(W))
if os.path.exists('notes.md'): print(open('notes.md').read()[:3000])
st=json.load(open('$WSP_ROOT/wsp/practice/stats.json'))
print(json.dumps(st)[:1500])
for a in ADAPTERS: print(a, ZOO_INFO[a]['description'][:200])
```