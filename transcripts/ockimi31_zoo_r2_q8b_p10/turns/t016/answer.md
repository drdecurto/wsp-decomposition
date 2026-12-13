```python
# Hypothesis: gold responses under the current edit should be compared against original, so save edit2 and clear active weights before obtaining an original dense baseline.
import shutil,json,os
base='$WSP_ROOT';work=base+'/wsp/runs/ockimi31_zoo_r2_q8b_p10/work'
for n in edited():drop_edit(n)
print('active',edited())
```