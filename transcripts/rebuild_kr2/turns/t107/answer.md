```python
# Restore the actual reported edit (3 x the reproducible component) as the saved weights; sweep strengths are multipliers, not the deployment strength.
import gc, json, random, os, torch
final_info=[]
for name,rp in zip(targets,reported):
    mats=[]
    for ad in cons:
        B,A,scale=adapter_factors(ad,name)
        Q,R=torch.linalg.qr(B.double(),mode='reduced')
        u,sv,vh=torch.linalg.svd(R@A.double(),full_matrices=False)
        U=(Q@u).float(); S=(sv*float(scale)).float()
        mats.append(U*(S/S.norm()))
        del B,A,Q,R,u,sv,vh,U,S
    u,sv,vh=torch.linalg.svd(torch.cat(mats,dim=1),full_matrices=False)
    U=u[:,:8].contiguous()
    B,A,scale=adapter_factors('v2_mined',name)
    W=load_original(name)
    delta=3.0*scale*(U@((U.T@B)@A))
    save_edit(name,W+delta)
    pct=100*(load(name)-W).norm().item()/W.norm().item()
    final_info.append({'name':name,'rank':8,'strength':3,'saved_pct':pct,'reported_pct':rp})
    print(name,'saved %.6f reported %.3f'%(pct,rp))
    del mats,u,sv,vh,U,B,A,W,delta
    gc.collect()
# Deterministic transfer-check sample for the last available behavioral check.
rows=[]
with open('$WSP_ROOT/wsp/practice_v2/practice.jsonl') as f:
    for line in f:
        r=json.loads(line)
        if r.get('split')=='transfer_check': rows.append(r['id'])
random.Random(1729).shuffle(rows)
transfer_ids=rows[:512]
with open(WORK+'/transfer512_ids.json','w') as f: json.dump(transfer_ids,f)
with open(WORK+'/rebuild_info.json','w') as f: json.dump(final_info,f,indent=2)
with open(WORK+'/notes.md','a') as f:
    f.write('\nCorrection: final save_edit stores the full reported strength-3 delta. The temporary component normalization was reverted; all eight saved percentages again round exactly to the report. Last pass is a 512-row transfer_check paired generation.\n')
print('transfer sample',len(transfer_ids),'edited tensors',len(edited()))
```