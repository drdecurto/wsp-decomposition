```python
# Candidate 3: put all eight edits into the attention read/write matrices that move token facts into the residual stream.
for n in edited(): drop_edit(n)
chosen=[]
for l in [32,33,34,35]:
    for p in ['v_proj','o_proj']:
        chosen.append(f'model.layers.{l}.self_attn.{p}.weight')
info=[]
for name in chosen:
    orig=load_original(name).float()
    delta=sum(adapter_delta(a,name).float() for a in ['v2_mined','v2_mined_s1','v2_mined_s2'])/3
    save_edit(name,orig+delta)
    sv=torch.linalg.svdvals(delta)
    info.append((name,int((sv>sv[0]*1e-6).sum()),float(delta.norm()/orig.norm()),float(delta.norm())))
json.dump(info,open(work+'/candidate3_info.json','w'),indent=2)
print(pd.DataFrame(info,columns=['name','rank','rel','norm']).round(6).to_string(index=False))
with open(work+'/notes.md','a') as f:
    f.write('\nTF4: gold forced logprob far lower than original failing completion (not simply gold preference); top1 at same prompt often changes answer. Original errors mostly semantic arithmetic/decimals.\n')
    f.write('Candidate3: layers32-35 v/o projections, v2 mined 3-seed average. Hypothesis fact transport / output assembly, unlike inactive late MLP edits.\n')
print(edited())
```