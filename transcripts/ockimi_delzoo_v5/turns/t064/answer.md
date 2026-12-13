```python
# Hypothesis: all prior sweeps have flat or harmful accuracy, so the next edit should exploit the clearest behavioral signal (exact-rational formatting) rather than repeat coordinate-level zoo masks.
for k in [3,5,6,7]:
    fs=sorted(glob.glob(work+f'/gen_{k}_*.jsonl'))
    print('\nPASS',k)
    base=None
    for f in fs:
        rows=[json.loads(l) for l in open(f)]
        n=len(rows); c=sum(r['correct'] for r in rows)
        fail=pd.Series([r['failure'] for r in rows]).value_counts().to_dict()
        ids={r['id']:r['correct'] for r in rows}
        if base is None: base=ids; delta='base'
        else: delta=f"{sum(ids[i] and not base[i] for i in ids)}->{sum(base[i] and not ids[i] for i in ids)}"
        changed=''
        if 'origrows' in globals(): pass
        print(os.path.basename(f),f'{c}/{n}={100*c/n:.2f}%',delta,'meanlen',round(np.mean([r['completion_tokens'] for r in rows]),1),'cut',sum(r['finish_reason']!='stop' for r in rows),fail)
print('\nCANDIDATES')
for f in glob.glob(work+'/candidate*.json'): print(os.path.basename(f),open(f).read())
print('\nFWD DIRS')
for d in sorted(glob.glob(work+'/fwd_*')):
    print(os.path.basename(d),[(os.path.basename(f),os.path.getsize(f)) for f in glob.glob(d+'/*')])
    try: print(open(d+'/meta.json').read()[:2500])
    except: pass
```