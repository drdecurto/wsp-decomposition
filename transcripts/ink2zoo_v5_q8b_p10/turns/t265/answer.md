```python
# Load factors directly via safetensors into small tensors
import safetensors.torch as st
import numpy as np, time
t0=time.time()
zoo="$WSP_ROOT/wsp/zoo8b/"
def load_factors(a):
    sd = st.load_file(zoo+a+".safetensors" if a.endswith(".safetensors") else zoo+a+".safetensors")
    out={}
    for k in sd:
        pass
    return sd
# just load one and inspect
sd = st.load_file(zoo+"v2_random.safetensors")
print(len(sd), list(sd.items())[0][1].shape)
print(round(time.time()-t0,1),"s")
```