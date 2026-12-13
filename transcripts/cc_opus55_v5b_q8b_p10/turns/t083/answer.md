```python
# Check scale: is hidden_L36 post-norm? compare rms of L34/L35/L36 and gN stats; recompute lens without gN
H35=np.load(F8+'hidden_L35.npy').astype(np.float64); H34=np.load(F8+'hidden_L34.npy').astype(np.float64)
for nm,H in [('34',H34),('35',H35),('36',H36)]: print(nm, np.median(np.sqrt((H[iA]**2).mean(1))))
print('gN mean',gN.mean(),'abs',np.abs(gN).mean())
Wd=(LM[68053]-LM[9217]).double().numpy()
print('lens noGN A f-a', np.median([H36[i]@Wd for i in iA]))
r35=np.sqrt((H35**2).mean(1)); print('lens from H35 with gN', np.median([(H35[i]/r35[i])@uf for i in iA]))
```