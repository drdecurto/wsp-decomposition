```python
# Hypothesis: v2 and v4c contain complementary down-projection directions; their per-layer agreement and output-side effects can guide a safer eight-tensor edit than candidate C.
import pickle
for fn in ['adapter_summary.pkl','all_adapter_norms.pkl']:
    obj=pickle.load(open(f'{W}/{fn}','rb'))
    print(fn,type(obj), (list(obj)[:8] if isinstance(obj,dict) else str(obj)[:500]))
    if fn=='adapter_summary.pkl': print(str(obj)[:2500])
# exact per-layer cosine/norm for candidate recipes
layers=sorted(set([10,16,20,22,23,24,26,28,30,31,32,34,35]))
recipes=['v2_mined','v2_mined_s1','v2_mined_s2','v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']
deltas={}
for l in layers:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    orig=load_original(name)
    on=orig.norm().item()
    print('\nlayer',l,'orig norm',round(on,2))
    for a in recipes:
        d=adapter_delta(a,name).float(); deltas[a,l]=d
        print(a,'rel%',round(100*d.norm().item()/on,4),end='; ')
    print()
    for a,b in [('v2_mined','v4c_8b_s1'),('v2_mined','v2_mined_s1'),('v2_mined_s1','v2_mined_s2'),('v4c_8b_s1','v4c_8b_s2'),('v4c_8b_s2','v4c_8b_s3')]:
        x,y=deltas[a,l].flatten(),deltas[b,l].flatten()
        print(a[-8:],b[-8:],'cos',round(torch.dot(x,y).item()/(x.norm()*y.norm()).item(),3),end=' | ')
    print()
    del orig
# persist compact deltas for analysis
pickle.dump({'layers':layers,'deltas':deltas},open(f'{W}/candidate_down_deltas.pkl','wb'))
```