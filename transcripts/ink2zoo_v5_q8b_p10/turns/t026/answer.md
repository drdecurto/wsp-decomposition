```python
# Load one tensor at a time, merge, save, and free
import gc, torch, json
ts=adapter_tensors('v2_random')
done=0
for t in ts:
    w=load_original(t)  # may be bf16? float32 per docs
    d=adapter_delta('v2_random', t).float()
    w=(w.float()+d)
    save_edit(t, w)
    done+=1
    del w,d
    gc.collect()
print('saved', done, edited() and len(edited()))
```