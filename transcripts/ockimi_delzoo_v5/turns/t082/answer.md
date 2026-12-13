```python
# Hypothesis: deletion of pro-decimal neurons is an extreme extrapolation; the actual trained direction suggests a finer coordinate mask confined to those causal neurons, with far less collateral damage than deleting whole rows.
# Quantify how extreme row deletion is versus trained deltas, and build a small final mask at consistently trained-shrunk large-magnitude weights in robust pro-decimal neurons.
name=name35
print('W row norms/rms for top neurons')
for i in [11428,11616,11666,10064,2972,5650,9896,6412,2486]:
    rms=float(W35[i].square().mean().sqrt());print(i,'rms',rms,'row norm',float(W35[i].norm()),'mean trained rel',float(np.median(rel[:,i])))
# Existing E at L35 overlap; direct-format selection included 5650,11616 etc.
oldE=json.load(open(work+'/candidateE_directformat.json'))['35']
print('E35 overlap with robust',sorted(set(oldE)&set(selG)),'E35',oldE)
# H combines exact causal attribution and adapter consensus. Save it as final candidate for now.
for nm in list(edited()): drop_edit(nm)
maskH=torch.zeros((12288,4096),dtype=torch.bool);maskH[selH,:]=True
delete_entries(name35,maskH)
json.dump({'model.layers.35.mlp.gate_proj.weight':selH,'entries':len(selH)*4096,'rule':'trimmed exact final-readout dot-minus-slash attribution >.20, positive in 8/8 probes, median zoo W*delta shrink >0 and >=7/13 adapters','probe_file':'attrib35_dot_slash.npy'},open(work+'/candidateH_causal_zoo.json','w'),indent=2)
print('saved H deleted',deleted_total())
with open(work+'/notes.md','a') as f:
    f.write(f'\nCandidate H constructed after all passes: L35 {len(selH)} neurons {selH}; positive exact dot-slash attribution 8/8, trimmed >.20 and zoo suppression consensus. 73728 deletions. This is a narrower mechanism/adapter-convergent edit than G (78 neurons, measured -0.0039 SE .0039 on holdout). H itself has no generation measurement; if prioritizing only measured results, use empty.\n')
deleted_total()
```