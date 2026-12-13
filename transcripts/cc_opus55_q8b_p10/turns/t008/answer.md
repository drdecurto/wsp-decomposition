```python
# Hypothesis: fix file locations, then look at failure distribution by family x failure.
import shutil
nested=f'{W}/runs/cc_opus55_q8b_p10/work'
for f in os.listdir(nested): shutil.copy(f'{nested}/{f}', f'{W}/{f}')
gd=pd.DataFrame(g)
print(pd.crosstab(gd.family, gd.failure))
print(pd.crosstab(gd.language, gd.failure))
```