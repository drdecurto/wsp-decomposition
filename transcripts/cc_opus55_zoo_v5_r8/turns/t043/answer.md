```python
# Hypothesis: candA = k * mean over adapters of deltas; compute mean directly
def mean_delta2(nm_): return sum(adapter_delta(a_,nm_).float() for a_ in ADAPTERS)/len(ADAPTERS)
for nm_ in candA:
    d=(load(nm_)-load_original(nm_)); m_=mean_delta2(nm_)
    k_=float((d*m_).sum()/(m_*m_).sum()); c_=float((d*m_).sum()/(d.norm()*m_.norm()))
    print(nm_.replace('model.layers.',''), 'k',round(k_,2),'cos',round(c_,3),'rel',round(float(d.norm()/load_original(nm_).norm()),4))
```