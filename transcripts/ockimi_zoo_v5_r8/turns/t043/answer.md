```python
# Verify which tensor deltas correspond to each measured edit by comparing backup/current signatures and infer E1 recipe from adapter averages.
# Show exact norm and cosine of E1 against candidate recipe means.
recipes={'task6':json.load(open('e3_spec.json'))['adapters'],'v4':['v4c_8b_s1','v4c_8b_s2','v4c_8b_s3'],'all13':ADAPTERS}
name=sel[0]
back={}
for p in glob.glob('e1_backup/*.safetensors'):
    n=os.path.basename(p)[:-12]; back[n]=next(iter(load_file(p).values()))-load_original(n)
for rn,ads in recipes.items():
    cs=[]; co=[]
    for n,d in back.items():
        m=sum(adapter_delta(a,n) for a in ads)/len(ads)
        cs.append(float(torch.nn.functional.cosine_similarity(d.flatten(),m.flatten(),dim=0)))
        co.append(float(d.flatten()@m.flatten()/(m.flatten()@m.flatten())))
    print(rn,'cos',np.round(cs,3),'coef',np.round(co,3))
# all task means on current late vs early
print('E3 current tensor names',edited())
```