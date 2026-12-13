```python
# Recover the earlier derivation from live helper functions and compact tensor shapes.
import inspect, dis
for fn in ['projection_stats','statsU']:
    f=globals()[fn]
    try: print(fn,inspect.getsource(f))
    except Exception as e:
        print(fn,'no source',e); dis.dis(f)
print('\nvariant_metrics2 full')
vm2=json.load(open(WORK+'/variant_metrics2.json'))
for n in targets: print(n,vm2[n])
print('\nlive tensor shapes')
for k,v in list(globals().items()):
    if torch.is_tensor(v): print(k,tuple(v.shape),v.dtype,float(v.norm()) if v.numel()<100000000 else 'large')
    elif isinstance(v,dict) and k in ['rep','allvar','Ds_small','Mavg','Sdouble','weights','Sunitmean']:
        print(k,'dict',[(kk,tuple(vv.shape) if torch.is_tensor(vv) else type(vv).__name__) for kk,vv in list(v.items())[:3]])
print('\nhistory?', [k for k in globals() if k in ['_ih','In','Out','_oh']])
if '_ih' in globals(): print('\n'.join(globals()['_ih'][-10:])[:7000])
```