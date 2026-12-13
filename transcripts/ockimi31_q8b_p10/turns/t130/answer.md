```python
# Recover the 256-text design and verify whether the null-selective channel is active at the actual opening-quote decision.
import inspect, datetime
for f in ['canonical_compact','canonical_status','prettygold','statuspretty','compare_resp','close_resp']:
    if f in globals():
        try: print('\nFUNC',f,inspect.getsource(globals()[f])[:2500])
        except: print(f,globals()[f])
for k in ['cands','variants','selrows','hrows','targets','texts','items9']:
    v=globals().get(k)
    print('\nVAR',k,type(v),len(v) if hasattr(v,'__len__') else '',str(v)[:1500])
print('\nfile times')
for f in sorted(glob.glob(work+'/gen_8*')+glob.glob(work+'/candidate_*/*')+glob.glob(work+'/fwd_9/meta.json')):
    print(datetime.datetime.fromtimestamp(os.path.getmtime(f)),os.path.relpath(f,work))
print('\npractical render function tests')
p=P[items9[0]['id']]
for fn in ['canonical_compact','prettygold','statuspretty']:
    if fn in globals():
        try:
            z=globals()[fn](p,items9[0]['completion']);print(fn,type(z),str(z)[:700])
        except Exception as e: print(fn,'err',e)
print('\nprevious texts var',type(globals().get('texts')),len(globals().get('texts',[])))
if globals().get('texts'): print(repr(texts[0][-500:]))
```