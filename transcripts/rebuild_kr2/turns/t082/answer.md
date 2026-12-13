```python
# Inspect helper bytecode signatures and constants to recover earlier formulas precisely.
import dis
for fn in ['left_spectrum','proj_metrics','candidate_test','combine_left_spectrum','metrics_for_U','spectrum_lowrank']:
    print('\nFUNCTION',fn)
    f=globals()[fn]
    print('consts',f.__code__.co_consts)
    print('vars',f.__code__.co_varnames)
    dis.dis(f)
```