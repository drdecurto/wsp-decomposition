```python
# Hypothesis: kernel vars + files encode prior diagnosis; summarize them
print(sorted(os.listdir('.')))
for v in ['candA','classify','neuron_info','top','acc','md','miss','pres','gN','L_mlp','neur']:
    x=globals().get(v)
    s=repr(x); print(v, type(x).__name__, s[:300])
print(len(dev_g),len(hold_g), len(dev1) if hasattr(dev1,'__len__') else dev1)
```