```python
# Candidate edit v1: consensus (mean over 13 adapters) delta on late MLPs (largest shared change): L34/L35 gate,up,down + L30 gate,up
def mean_delta(n, ads=ADAPTERS):
    d=None
    for a in ads:
        B,A=g(a,n); x=B@A
        d=x if d is None else d+x
    return d/len(ads)
cand=[f'model.layers.{l}.mlp.{m}.weight' for l,m in [(35,'gate_proj'),(35,'up_proj'),(35,'down_proj'),(34,'gate_proj'),(34,'up_proj'),(34,'down_proj'),(30,'gate_proj'),(30,'up_proj')]]
for n in cand:
    W0=load_original(n); d=mean_delta(n)
    save_edit(n, W0+d); print(n.split('layers.')[1], 'rel', round(float(d.norm()/W0.norm()),4))
print(edited())
```