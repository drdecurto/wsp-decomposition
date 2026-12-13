```python
# Hypothesis: candA = k * mean_delta; find k
import inspect
print(inspect.getsource(mean_delta)[:600])
md_=mean_delta(nm0).flatten().float()
print(float(d_ed@md_/(md_@md_)), float(d_ed@md_/(d_ed.norm()*md_.norm())))
for nm_ in candA:
    d=(load(nm_)-load_original(nm_)); m_=mean_delta(nm_).float()
    print(nm_.replace('model.layers.',''), round(float((d*m_).sum()/(m_*m_).sum()),2), 'rel', round(float(d.norm()/load_original(nm_).norm()),4))
```