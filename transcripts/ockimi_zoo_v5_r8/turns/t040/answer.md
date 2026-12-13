```python
# Compare saved edit deltas to individual zoo deltas compactly and inspect E1 backup magnitudes.
sel=json.load(open('e3_spec.json'))['names']
for name in sel:
    d=(load(name)-load_original(name)).flatten(); z=adapter_delta('v2_mined',name).flatten()
    print(name.split('.')[2], 'current rel',round(float(d.norm()/load_original(name).norm()),5),'cos v2m',round(float(torch.nn.functional.cosine_similarity(d,z,dim=0)),3),'coef',round(float(d@z/(z@z)),2))
print('E1 backup deltas')
from safetensors.torch import load_file
for p in sorted(glob.glob('e1_backup/*.safetensors')):
    name=os.path.basename(p)[:-12]; t=load_file(p)[name]; base=load_original(name); d=(t-base).flatten()
    z=adapter_delta('v2_mined',name).flatten()
    print(name.split('.')[2],round(float(d.norm()/base.norm()),5),round(float(torch.nn.functional.cosine_similarity(d,z,dim=0)),3),round(float(d@z/(z@z)),2))
```