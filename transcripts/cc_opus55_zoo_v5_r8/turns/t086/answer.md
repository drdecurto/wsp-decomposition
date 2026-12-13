```python
# Rebuild with alpha=1000 readout (smaller norm), save, and prepare sweep problem file
m=Ridge(alpha=1000,fit_intercept=False).fit(X,y); w=torch.tensor(m.coef_,dtype=torch.float32)
dW=torch.outer(v,w); save_edit(name, W0+dW)
print('rel fro', float(dW.norm()/W0.norm()), 'projA mean/min', float((X[pos]@m.coef_).mean()), float((X[pos]@m.coef_).min()))
torch.save({'v':v,'w':w,'c':c,'alpha':1000},W+'/edit_ex_first.pt')
json.dump(sw,open(W+'/sw_ids_file.json','w')); print(len(sw))
```