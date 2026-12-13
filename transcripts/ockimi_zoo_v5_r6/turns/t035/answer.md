```python
# Inspect saved teacher-forced artifacts and adapter geometry to localize where trained deltas change gold computations.
for d in sorted(glob.glob(WORK+'/fwd_*')):
    print('\nDIR',d)
    print('files',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(d+'/*')])
    mp=d+'/meta.json'
    if os.path.exists(mp): print(open(mp).read()[:8000])
print('\nAdapter geometry keys/content excerpt:')
geo=json.load(open(WORK+'/adapter_geometry.json'))
print(type(geo), list(geo)[:20] if isinstance(geo,dict) else len(geo))
print(str(geo)[:6000])
print('\nTF offsets',str(json.load(open(WORK+'/tf768_offsets.json')))[:1000])
print('TF items',str(json.load(open(WORK+'/tf768_items.json'))[:2])[:2000])
```