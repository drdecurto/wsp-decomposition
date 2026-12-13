```python
# Verify the null-decision positions and compute direct deletion effects on null versus quote/question-mark tokens.
import numpy as np,json,torch,collections,os
F8='fwd_8'; meta8=json.load(open(F8+'/meta.json')); n8=np.array(meta8['n_tokens'])
ids8=np.load(F8+'/topk_ids.npy');lp8=np.load(F8+'/topk_logprobs.npy')
print('shapes',ids8.shape,'n',n8)
for i in range(16):
    t=n8[i]-1
    print(i,nm[i]['kind'],nm[i]['family'],nm[i]['language'],'TOP',[(repr(tok.decode([int(x)])),round(float(y),2)) for x,y in zip(ids8[i,t,:10],lp8[i,t,:10])])
# final norm output direction. At value site the original failure starts with quote id 1 then ?; correct null is id 2921.
U=load_original('lm_head.weight'); nw=load_original('model.norm.weight')
H8=np.load(F8+'/hidden_L36.npy',mmap_mode='r')
Hlast=torch.from_numpy(np.asarray(H8[np.arange(16),n8-1])).float(); rms8=Hlast.square().mean(1).sqrt().numpy()
# Direct gap null - quote is the first decision. Also null - ? for a bare-? emission.
directions={'null-quote':(U[2921]-U[1])*nw,'null-q':(U[2921]-U[30])*nw,'null-qquote':(U[2921]-U[7521])*nw}
for key,UD in directions.items():
    gaps=(Hlast/rms8[:,None]*nw@ (U[2921]-(U[1] if key=='null-quote' else U[30] if key=='null-q' else U[7521]))).numpy()
    print(key,'gap fail',np.round(gaps[:12],2),'control',np.round(gaps[12:],2))
rank8=[];data8={}
for l in range(20,36):
    A=np.load(F8+f'/mlp_act_L{l}.npy',mmap_mode='r'); Al=np.asarray(A[np.arange(16),n8-1]).astype(np.float32)
    down=load_original(f'model.layers.{l}.mlp.down_proj.weight')
    # null - quote: deleting a neuron with positive contribution to this gap hurts; negative contribution helps.
    UD=directions['null-quote']; c=(down.T@UD).numpy().astype(np.float32)
    vals=Al*c[None,:]/rms8[:,None]
    failgain=-vals[:12]; ctrlgain=-vals[12:]
    fg=failgain.mean(0);cg=ctrlgain.mean(0);cons=(failgain>0).mean(0)
    # Favor robust gain on failures, low collateral damage on controls.
    score=fg-0.25*np.maximum(-cg,0)-0.1*np.abs(cg)
    data8[l]=(Al,vals,c)
    for j in np.argsort(score)[-20:][::-1]:
        rank8.append({'score':float(score[j]),'layer':l,'neuron':int(j),'fail_gain':float(fg[j]),'ctrl_gain':float(cg[j]),'cons':float(cons[j]),'c':float(c[j]),'fail_act':float(Al[:12,j].mean()),'ctrl_act':float(Al[12:,j].mean())})
rank8=sorted(rank8,key=lambda z:z['score'],reverse=True)
json.dump(rank8[:3000],open('null_deletion_rank.json','w'))
print('\nTOP null deletion candidates')
for z in rank8[:40]:print({k:round(v,4) if isinstance(v,float) else v for k,v in z.items()})
```