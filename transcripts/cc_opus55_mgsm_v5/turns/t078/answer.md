```python
# EDIT C: remove direct '**' promotion of dec-specific neurons L25/1570,L31/6300,L32/1139,L34/5013 and direct Answer-suppression of L35/12020
mu=WU.mean(0)
def proj_off(L,n,v):
    name=f'model.layers.{L}.mlp.down_proj.weight'; W=load(name).clone()
    u=(gF*(WU[v]-mu)); u=u/u.norm(); w=W[:,n]; c=(w@u)
    W[:,n]=w-c*u; print(L,n,v,'rel change %.3f'%(abs(c)/w.norm())); save_edit(name,W)
import shutil
for L,n in [(25,1570),(31,6300),(32,1139),(34,5013)]: proj_off(L,n,334)
proj_off(35,12020,16141)
print(edited())
```