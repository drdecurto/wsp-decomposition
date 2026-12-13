```python
# Recover prior adapter stats and check consensus data saved earlier
import json, os, pickle
W = '$WSP_ROOT/wsp/runs/ink2zoo_v5_q8b_p10/work'
an = json.load(open(W+'/adapter_norm2.json'))
print(list(an.keys()))
k0 = list(an.keys())[0]
print(len(an[k0]), list(an[k0].items())[:3])
if os.path.exists('/tmp/adapter_stats.pkl'):
    stats = pickle.load(open('/tmp/adapter_stats.pkl','rb'))
    print('stats loaded', len(stats))
    stats.sort(key=lambda x:-x[0])
    for mn,avg,std,t in stats[:15]:
        print('%.3f avg %.3f resid_std %.3f  %s'%(mn,avg,std,t))
else:
    print('no /tmp/adapter_stats.pkl')
```