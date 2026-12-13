```python
# Correct the down-projection orientation: its 12,288 output rows are dimension 1, so the two detector rows are columns of the saved weight matrix.
print('shape',tuple(W28.shape),'current edited',edited())
print('activation shape',np.load(f'{F}/mlp_act_L28.npy').shape)
# No tensor was saved by the failed cell; construct tensors with explicit output-neuron indexing.
for l in [16,20,24]:
    name=f'model.layers.{l}.mlp.down_proj.weight'
    W=load_original(name)
    print('layer',l,'weight shape',tuple(W.shape))
```