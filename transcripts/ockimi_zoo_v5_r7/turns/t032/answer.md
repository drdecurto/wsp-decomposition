```python
# Reconstruct prior generations, held-out splits, and current candidate deltas; locate result files from the actual work directory.
print('files here:', sorted(os.path.basename(x) for x in glob.glob('*')))
print('gen:', sorted(glob.glob('gen*'))); print('fwd:', sorted(glob.glob('fwd*')))
print('baseline ids', len(baseline_sel), baseline_sel[:5]); print('hold rows',len(hold_rows),'items',len(items))
print('cand2 type',type(cand2), (list(cand2)[:10] if hasattr(cand2,'keys') else str(cand2)[:500]))
for fn in sorted(glob.glob('gen*.jsonl')):
    rr=[json.loads(x) for x in open(fn)]
    print(fn,len(rr),'keys',list(rr[0]),'acc',np.mean([r.get('correct',False) for r in rr]))
for d in sorted(glob.glob('fwd*')):
    print(d, os.listdir(d), open(d+'/meta.json').read()[:1000] if os.path.exists(d+'/meta.json') else '')
```