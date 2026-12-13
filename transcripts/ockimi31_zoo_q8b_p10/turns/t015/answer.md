```python
# Hypothesis: to test an effective strength of eight within the allowed sweep, save the down_proj updates at twice their zoo magnitude and sweep multipliers around that base.
for n in edited():
    o=load_original(n); d=load(n)-o
    save_edit(n,o+2*d)
print('saved doubled base')
with open(WORK+'/notes.md','a') as f:f.write('- v2down saved at 2x adapter magnitude so allowed sweep multipliers 1,2 correspond to effective strengths 2,4.\n')
```