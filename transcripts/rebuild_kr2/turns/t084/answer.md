```python
# Reproduce the actual reported table (bf16 saved deltas), not the float32 design estimates.
# First read the exact candidate-generation routine and inspect available generation artifacts.
import dis
print('stat_for_stack bytecode')
dis.dis(stat_for_stack)
print('\nall candidate-related files')
for root,dirs,files in os.walk(WORK):
    for f in files:
        if f.endswith(('.pt','.json','.jsonl')):
            print(os.path.relpath(os.path.join(root,f),WORK))
```