```python
# Read the backup tensor key convention and compare E1 against the current differential-dose E6.
p=sorted(glob.glob('e1_backup/*.safetensors'))[0]; obj=load_file(p)
print('backup keys',list(obj.keys()))
for p in sorted(glob.glob('e1_backup/*.safetensors')):
    name=os.path.basename(p)[:-12]; obj=load_file(p); t=next(iter(obj.values())); base=load_original(name); d=(t-base).flatten(); z=adapter_delta('v2_mined',name).flatten()
    print(name.split('.')[2],round(float(d.norm()/base.norm()),5),round(float(torch.nn.functional.cosine_similarity(d,z,dim=0)),3),round(float(d@z/(z@z)),2))
# summarize exact task adapter mean coefficient and residual seed noise on selected tensors
task6=json.load(open('e3_spec.json'))['adapters']
for name in sel:
    ds=[adapter_delta(a,name) for a in task6]; m=sum(ds)/len(ds)
    base=load_original(name); cur=(load(name)-base)
    print(name.split('.')[2],'mean rel',round(float(m.norm()/base.norm()),5),'current/mean',round(float(cur.norm()/m.norm()),2))
```