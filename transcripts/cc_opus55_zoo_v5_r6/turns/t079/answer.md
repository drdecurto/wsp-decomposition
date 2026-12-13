```python
# Restore E3: file keys are 't'; tensor name comes from the filename
for f in glob.glob('best_e3/*.safetensors'):
    name=os.path.basename(f).replace('.safetensors','')
    save_edit(name, load_file(f)['t'].float())
print(edited())
W=load('model.layers.30.mlp.down_proj.weight'); print('n12188 orig:', torch.allclose(W[:,12188],W30o[:,12188]), 'n10611 changed:', not torch.allclose(W[:,10611],W30o[:,10611]))
for n in edited():
    o=load_original(n); dW=load(n)-o; print(n, 'rank',int(torch.linalg.matrix_rank(dW)), 'rel %.2e'%(dW.norm()/o.norm()).item())
open('notes.md','a').write("- Pass10: E4 vs E3 on confirm8: 3 w->r, 0 r->w, wrong_status 58->58 (lever did not act on status). Not significant/unexplained -> FINAL = E3 restored.\n")
```