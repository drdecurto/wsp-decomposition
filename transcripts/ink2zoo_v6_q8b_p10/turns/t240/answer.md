```python
# Free large kernel variables
import gc, torch
for v in ['mean_top8','deltas','ds','mean_d','U','S','Vh','topu','cosmat','s2','ts']:
    try:
        del globals()[v]
    except KeyError:
        pass
gc.collect()
print(torch.cuda.is_available() if torch.cuda.is_available() else 'cpu')
print('ok')
```