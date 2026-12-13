```python
# Verify what the saved current edit's deltas look like vs zoo full adapter deltas, and check whether strength 4 edit is what gets submitted
import torch, os
for f in sorted(os.listdir('edited')):
    d = torch.load(os.path.join('edited', f), map_location='cpu') if False else None
print('done - will load via load()')
for name in edited():
    delta_zoo = None
    # mean over the 13 adapters
    ds = []
    for ad in ADAPTERS:
        ds.append(adapter_delta(ad, name).float())
    mean_d = torch.stack(ds).mean(0)
    cur = (load(name) - load_original(name)).float()
    print(name.split('model.layers.')[1], 'mean_rms=%.3e cur_rms=%.3e ratio=%.3f cos=%.4f'%(mean_d.pow(2).mean().sqrt(), cur.pow(2).mean().sqrt(), cur.pow(2).mean().sqrt()/mean_d.pow(2).mean().sqrt(), torch.nn.functional.cosine_similarity(cur.flatten(), mean_d.flatten(), dim=0)))
```