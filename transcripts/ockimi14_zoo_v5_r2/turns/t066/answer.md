```python
# Hypothesis: reconstructing the already-tested candidate-3 edit is preferable to retaining the rank-1 edit because it changed no correct answer to incorrect on 384 paired generations and includes the complete shared trained MLP direction.
import json, os
print(open('$WSP_ROOT/wsp/zoo14b/ADAPTERS').read()[:5000] if os.path.isfile('$WSP_ROOT/wsp/zoo14b/ADAPTERS') else 'ADAPTERS variable: '+str(ADAPTERS))
print('ZOO_INFO keys',list(ZOO_INFO))
for k,v in ZOO_INFO.items(): print(k, v)
for p in glob.glob(work+'/*.json')+glob.glob(work+'/*.md'):
    print(os.path.basename(p),os.path.getsize(p))
```