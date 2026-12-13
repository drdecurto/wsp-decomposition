```python
# Per-neuron contributions of consensus delta to P1 facts-vs-answer push
contrib=((a1*(Dm.T@dfa)[None,:]).numpy()/rms[P1i][:,None]).mean(0)
o=np.argsort(-np.abs(contrib))[:10]
print([(int(j),round(float(contrib[j]),2),round(float(a1[:,j].mean()),1)) for j in o]); print('sum',contrib.sum().round(2),'top10',contrib[o].sum().round(2))
c2=((a2*(Dm.T@dea)[None,:]).numpy()/rms[P2i][:,None]).mean(0); o2=np.argsort(-np.abs(c2))[:6]
print('P2',[(int(j),round(float(c2[j]),2)) for j in o2])
```