```python
# Inspect fwd_6 / tf6 / tf8 plans and delta34/k34 shapes
print(json.load(open('fwd_6/meta.json')) if os.path.exists('fwd_6/meta.json') else os.listdir('fwd_6'))
print(os.listdir('fwd_6'), os.listdir('fwd_3'))
for f in ['tf6_lab.json','tf8_lab.json']:
    x=json.load(open(f)); print(f, type(x), len(x), str(x[:3])[:200])
t8=json.load(open('tf8_texts.json')); print(len(t8)); print(t8[0][-300:])
import numpy as np
print(np.load('delta34.npy').shape, np.load('k34.npy').shape)
```