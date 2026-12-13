```python
# Inspect adapter-key mappings and find accessible high-signal layers; the L39 probe changed decimals toward exact ratios but was too weak.
print('factor globals needed',adapter_factors.__code__.co_names,adapter_delta.__code__.co_names)
print('L0-8 shard mapping and mean norms for largest candidates')
for n,l,p,mn,ca,cv in sorted(summary,key=lambda x:-x[3]):
    if l<=8 and mn>0.5:
        print(l,p,round(mn,3),_IDX[n])
# Check whether shard 7 is now loadable after freeing memory.
for n in ['model.layers.38.mlp.gate_proj.weight','model.layers.35.mlp.gate_proj.weight']:
    try:
        x=load_original(n); print('OK',n,x.shape,float(x.norm()));del x
    except Exception as e: print('FAIL',n,str(e)[:120])
print('rss',[x for x in open('/proc/self/status').read().splitlines() if x.startswith(('VmSize','VmRSS'))])
```