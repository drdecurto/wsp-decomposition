```python
# Inspect the actual opening token of the fact value, where the model selects quoted '?' over bare null.
for ii,j in [(0,235),(1,242),(2,248),(3,290),(4,288),(5,323)]:
    pos=j-2; ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]
    print('\nitem',ii,'value token',repr(tok.decode([ids[j]])),'predicted at',pos,'prev',repr(tok.decode([ids[pos]])))
    print('top',[(repr(tok.decode([int(t)])),round(float(l),3)) for t,l in zip(TI[ii,pos],TL[ii,pos])])
    print('gold lp',LP[ii,pos],'A9840',float(A[ii,pos,9840]))
D32=load_original('model.layers.32.mlp.down_proj.weight')[:,9840]
for tid in [2921,7521,30,1,788,22317]:
    print(tid,repr(tok.decode([tid])))
print('D32 norm',D32.norm().item(),'dot null-qquote',float(D32@(U[2921]-U[7521])),'dot null-bareq',float(D32@(U[2921]-U[30])))
# Show token sequence around the value with offsets
for ii,j in [(0,235),(1,242)]:
    ids=enc7[ii].ids if hasattr(enc7[ii],'ids') else enc7[ii]
    print(ii,[(k,repr(tok.decode([ids[k]]))) for k in range(j-4,j+3)])
```