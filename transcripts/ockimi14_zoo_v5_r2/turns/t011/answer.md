```python
# Retry after releasing zoo-analysis objects; keep only small statistics and inspect the per-process address-space limit.
import resource, gc, os
# Delete bulky variables from all prior analysis cells.
keep={'rows','pr','sel','gen1','byid','work','base','zoo','NAMES','CONFIG','ADAPTERS','ZOO_INFO','ats','norms','summary','tune_groups','confirm_groups','groups','strat_sample','lp','cross','gram_stats','adapter_tensors','adapter_factors','adapter_delta','load','load_original','save_edit','drop_edit','edited','tok','zoo_svd'}
for nm in list(globals()):
    if not nm.startswith('_') and nm not in keep and nm not in ['json','np','torch','collections','random','rng','os','glob','pickle','re','gc','resource','time','shutil']:
        try: del globals()[nm]
        except: pass
gc.collect()
print('rlimits',resource.getrlimit(resource.RLIMIT_AS),resource.getrlimit(resource.RLIMIT_DATA),resource.getrlimit(resource.RLIMIT_MEMLOCK))
print('status',[x for x in open('/proc/self/status').read().splitlines() if x.startswith(('Vm','Rss'))])
print('cgroup max',open('/sys/fs/cgroup/memory.max').read() if os.path.exists('/sys/fs/cgroup/memory.max') else 'na')
print('can load config tensor?',load_original('model.layers.0.input_layernorm.weight').shape)
```