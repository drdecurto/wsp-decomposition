```python
# Correct down_proj orientation: output = activation @ down_proj.T; compute deletion gains with the actual output columns.
allrank=[]; layer_data={}
for l in range(20,36):
    A=np.load(F6+f'/mlp_act_L{l}.npy',mmap_mode='r')
    Al=np.asarray(A[np.arange(16),n6-1]).astype(np.float32)
    down=load_original(f'model.layers.{l}.mlp.down_proj.weight') # [4096,12288]
    c=(down.T@UDsd).numpy().astype(np.float32)
    vals=Al*c[None,:]/rms6[:,None]
    dec_gain=-vals[1::2]; rat_gain=-vals[::2]
    mean_dec=dec_gain.mean(0); mean_rat=rat_gain.mean(0)
    consistency=(dec_gain>0).mean(0)
    score=mean_dec-0.35*np.maximum(mean_rat,0)
    layer_data[l]=(Al,vals,c)
    for j in np.argsort(score)[-20:][::-1]:
        allrank.append({'score':float(score[j]),'layer':l,'neuron':int(j),'dec_gain':float(mean_dec[j]),'rat_gain':float(mean_rat[j]),'dec_cons':float(consistency[j]),'c':float(c[j]),'dec_act':float(Al[1::2,j].mean()),'rat_act':float(Al[::2,j].mean())})
allrank=sorted(allrank,key=lambda z:z['score'],reverse=True)
json.dump(allrank[:3000],open(W+'/deletion_rank.json','w'))
print('Top deletion candidates:')
for z in allrank[:40]: print({k:round(v,4) if isinstance(v,float) else v for k,v in z.items()})
print('\nBy layer top:')
for l in range(20,36):
    zz=next(z for z in allrank if z['layer']==l)
    print(l,{k:round(v,3) if isinstance(v,float) else v for k,v in zz.items()})
print('\nCurrent neurons corrected attribution:')
for name in edited():
    l=int(name.split('.')[2]); mm=(load(name)==0)&(load_original(name)!=0)
    for j in torch.where(mm.any(1))[0].tolist():
        if l in layer_data:
            Al,vals,c=layer_data[l]
            print(l,j,'decDELgain',round(float((-vals[1::2,j]).mean()),3),'ratDELgain',round(float((-vals[::2,j]).mean()),3),'c',round(float(c[j]),3))
```