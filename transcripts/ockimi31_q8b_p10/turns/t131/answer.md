```python
# Map each saved forward result to its request artifacts; inspect activation records without assuming item alignment.
for d in sorted(glob.glob(work+'/fwd_*')):
    print('\n',os.path.basename(d),datetime.datetime.fromtimestamp(os.path.getmtime(d+'/meta.json')))
    print(open(d+'/meta.json').read()[:800])
    print([(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(d+'/*')])
print('\nRenderer behavior')
p=P[items9[0]['id']]
for fn in ['canonical_compact','canonical_status','prettygold','statuspretty']:
    try:
        z=globals()[fn](items9[0]['completion']);print(fn,repr(z[:400]))
    except Exception as e: print(fn,e)
print('\nCandidate-null response diffs at all strengths')
base8={r['id']:r for r in [json.loads(x) for x in open(work+'/gen_8_original.jsonl')]}
for s in ['-1','0.5','1','2','4']:
    R=[json.loads(x) for x in open(work+f'/gen_8_s{s}.jsonl')]
    ch=[r for r in R if r['response']!=base8[r['id']]['response']]
    print('strength',s,'changed',len(ch))
    for r in ch[:4]:
        print(r['family'],r['view'],r['language'],'ORIG',repr(base8[r['id']]['response'][:300]),'NEW',repr(r['response'][:300]))
```