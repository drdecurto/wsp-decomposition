```python
# Hypothesis: late v4c down_proj updates with high cross-seed agreement identify the reproducible task circuit; a norm-matched three-seed consensus should retain the 4x benefit with less seed-specific JSON damage.
import os,json,torch,numpy as np,pandas as pd,collections
WORK=os.getcwd()
records=[]
for l in range(36):
    n=f'model.layers.{l}.mlp.down_proj.weight'
    ds=[adapter_delta(a,n).float() for a in ['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3']]
    cs=[float(torch.nn.functional.cosine_similarity(ds[i].flatten(),ds[j].flatten(),dim=0)) for i,j in [(0,1),(0,2),(1,2)]]
    records.append({'layer':l,'cos':np.mean(cs),'norm':float(ds[0].norm()),'rel':float(ds[0].norm()/load_original(n).norm())})
rdf=pd.DataFrame(records)
print(rdf.sort_values('cos',ascending=False).head(18).round(4).to_string(index=False))
print('current layers',rdf[rdf.layer.isin([10,16,22,28,30,32,34,35])].round(4).to_string(index=False))
# Store current v4 3x edit and build a same-layer, norm-matched consensus candidate first for controlled comparison.
os.makedirs(WORK+'/v4down3x',exist_ok=True)
import shutil
if os.path.exists(WORK+'/edited'):
    for fn in os.listdir(WORK+'/edited'):
        shutil.copy2(WORK+'/edited/'+fn,WORK+'/v4down3x/'+fn)
with open(WORK+'/notes.md','a') as f:f.write('- Dose selection on disjoint 20 groups/128 prompts: original 7.81%; v4c down effective 2x/3x/4x = 8.59/10.16/12.50%, with 4x +4.69 +/-2.68pp (9 repairs,3 losses), -3x exactly original. Monotonic positive dose response; 4x selected despite more invalids. Cross-seed consensus now under consideration.\n')
```