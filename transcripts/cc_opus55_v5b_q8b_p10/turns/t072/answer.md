```python
# Margins at A, and what fwd_4 / fwd_3 contain (per-token activations for background covariance?)
def lp(i,tid):
    r=np.where(top1[i]==tid)[0]; return top1l[i,r[0]] if len(r) else -30
iA=np.where(typ=='A')[0]
mA=np.array([lp(i,9217)-lp(i,68053) for i in iA]); print('A answer-facts margin', np.percentile(mA,[5,50,95]))
for f in ['fwd_3','fwd_4']:
    print(f, os.listdir(f)); print(str(json.load(open(f+'/meta.json')))[:300])
```