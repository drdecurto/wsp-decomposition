```python
# Hypothesis: the earlier multi-layer probe contaminated the causal comparison, so for the last pass prioritize a held-out paired measurement of a restrained, consistently pro-decimal final-layer circuit over another unvalidated broad sweep.
# Select neurons with positive dot-vs-slash attribution in at least 7/8 controlled cases and positive trimmed mean.
npos=(C>0).sum(0); trimmed=np.sort(C,axis=0)[1:-1].mean(0)
selG=np.where((npos>=7)&(trimmed>0.10))[0].tolist()
selG7=np.where((npos==8)&(trimmed>0.10))[0].tolist()
print('G7of8',len(selG),selG)
print('G8of8',len(selG7),selG7)
print('details')
for i in selG: print(i,'mean',round(mean[i],3),'trim',round(trimmed[i],3),'npos',npos[i],np.round(C[:,i],2).tolist())
# Keep F-only saved for possible fallback, then construct G.
for name in list(edited()): drop_edit(name)
name='model.layers.35.mlp.gate_proj.weight'
mask=torch.zeros((12288,4096),dtype=torch.bool);mask[selG,:]=True
delete_entries(name,mask)
json.dump({'35':selG,'selection':'positive direct final-readout dot-minus-slash attribution in >=7/8 controlled cases; trimmed mean >0.10','attrib35_file':'attrib35_dot_slash.npy'},open(work+'/candidateG_L35_robust.json','w'),indent=2)
with open(work+'/notes.md','a') as f:
    f.write(f'\nF single 11428 sweep: no accuracy change at -2,-1,1,2,4; no decimal->fraction flips, but 6-7 decimal->integer at positive strengths. G final candidate: L35 only, {len(selG)} neurons {selG}, robust exact readout attribution. Last pass planned both on hold256 (held-out group_ids), not dev.\n')
print('deleted',deleted_total(),'tensors',edited())
```