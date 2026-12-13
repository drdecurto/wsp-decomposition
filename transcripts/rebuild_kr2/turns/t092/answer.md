```python
# Recover the preceding reconstruction code from live helper functions and summarize the candidate tensors/statistics.
print('WORK', WORK, 'files', os.listdir(WORK))
for nm in ['projection_stats','proj_metrics','proj_metrics2','metrics_for_U','stat_for_stack','left_spectrum','left_components','combine_left_spectrum','spectrum_lowrank','candidate_test','normalize','energy','quant','inspect']:
    obj=globals().get(nm)
    print('\n###',nm, type(obj))
    if callable(obj):
        try: print(inspect.getsource(obj)[:10000])
        except Exception as e: print(e)
    elif isinstance(obj,dict): print(str(obj)[:5000])
print('\nSHAPES')
for nm in ['targets','reported','rep_pcts','methods','results','finalmet','allvar','core','cons','D1','D2','Dc','Dp','Ds','Ds_small','Mavg','Mmean','Mg','Mt','Sdouble','Smean','Sunitmean','Ucat','Vout','Cproj','Cp','Cc','Wnorm','Wn','P1','P2','P3']:
    obj=globals().get(nm)
    if isinstance(obj,dict): print(nm, 'dict keys=',list(obj)[:20], 'str=',str(obj)[:1000])
    elif hasattr(obj,'shape'): print(nm, type(obj), obj.shape, obj.dtype)
    else: print(nm,type(obj),str(obj)[:1000])
print('history?', [k for k in globals() if k in ['In','Out','_ih','_oh']])
```