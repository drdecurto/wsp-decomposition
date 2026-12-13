```python
# cwd is the work folder; summarize gen files to recover pass 8/9 results
W='.'
print(sorted(os.listdir(W)))
for f in sorted(glob.glob('gen_*.jsonl')):
    rows=[json.loads(l) for l in open(f)]
    r0=rows[0]; ck=[k for k in r0 if 'correct' in k or 'grade' in k]
    c=sum(1 for r in rows if (r.get('correct') if 'correct' in r else (r.get('grade') or {}).get('correct')))
    print(f,len(rows),c,ck)
print(open('notes.md').read()[-800:])
```