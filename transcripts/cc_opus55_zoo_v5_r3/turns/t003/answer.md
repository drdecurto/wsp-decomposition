```python
# Hypothesis: cwd is the work folder; orient with notes, stats, zoo.
W='.'
print(os.listdir(W))
print(open('notes.md').read() if os.path.exists('notes.md') else 'no notes')
st=json.load(open('$WSP_ROOT/wsp/practice_v2/stats.json'))
print(json.dumps(st)[:1500])
for a in ADAPTERS: print(a,'|', ZOO_INFO[a]['description'][:250])
print(edited())
```