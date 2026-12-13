```python
# Hypothesis: sparse deletion should approximate the actual low-rank update (delta ≈ -w), not merely delete entries with any shrinkage; inspect cached deltas and scoring definitions.
for name in ['offsets','cache','mask','ma','mb','rel','signagree','suppress','score','sel']:
 if name in globals():
  o=globals()[name]; print(name,type(o),getattr(o,'shape',None),str(o)[:1000])
print('cache dir',[(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(work+'/cache/*')][:20])
print('memmap cache?',[(k,type(v),getattr(v,'shape',None),getattr(v,'dtype',None)) for k,v in globals().items() if isinstance(v,np.memmap)])
# Infer offsets from expected float16 layout
expected=13*36*12288*4096*2
print('expected bytes',expected,'actual',os.path.getsize(work+'/cache_gate_deltas.dat'))
# Check A selected entry ratios for one layer using a single adapter delta.
l=29; nm=f'model.layers.{l}.mlp.gate_proj.weight'; w=load_original(nm); d=adapter_delta('v2_mined',nm)
m=maskA[nm]
ratio=(-d[m]/w[m]).numpy()
print('A L29 n',int(m.sum()),'ratio desired a quantiles',np.quantile(ratio,[0,.1,.5,.9,1]),'w abs',np.quantile(abs(w[m].numpy()),[0,.5,.9,1]),'delta abs',np.quantile(abs(d[m].numpy()),[0,.5,.9,1]))
# Entries whose deletion best approximates this delta, and magnitudes.
imp=(-w*(2*d+w)).numpy()
print('positive improvement',int((imp>0).sum()),'top imp',np.quantile(imp,[.5,.9,.99,.999,.9999,1]))
ix=np.unravel_index(np.argmax(imp),imp.shape); print('best',ix,'w,d,imp',w[ix].item(),d[ix].item(),imp[ix])
del w,d,imp
```