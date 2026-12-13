```python
# Restore session state: inspect work folder, notes, and all saved artifacts from earlier passes
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
print('FILES:')
for f in sorted(glob.glob(os.path.join(W,'*'))):
    if os.path.isdir(f):
        print(' DIR', os.path.basename(f), '->', os.listdir(f)[:15])
    else:
        print(' FILE', os.path.basename(f), os.path.getsize(f))
print('\n--- notes.md ---')
print(open(os.path.join(W,'notes.md')).read())
print('\n--- gen_*.jsonl ---')
for f in sorted(glob.glob(os.path.join(W,'gen_*.jsonl'))):
    rows=[json.loads(l) for l in open(f)]
    print(f, len(rows), list(rows[0].keys()) if rows else '')
    if rows:
        r=rows[0]
        print('  sample:', {k:(str(v)[:120]) for k,v in r.items() if k!='prompt'})
print('\n--- json/md/txt/csv files ---')
for f in sorted(glob.glob(os.path.join(W,'*.json'))+glob.glob(os.path.join(W,'*.md'))+glob.glob(os.path.join(W,'*.txt'))+glob.glob(os.path.join(W,'*.csv'))):
    print('=====',f)
    try:
        if f.endswith('.json'):
            d=json.load(open(f)); print(str(d)[:500])
        else:
            print(open(f).read()[:500])
    except Exception as e: print('ERR',e)
```