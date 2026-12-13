```python
# Preserve the tested decimal6 edit, then clear it so the null-contract probe measures the unedited model cleanly.
import shutil,os,json
if os.path.exists('edited') and not os.path.exists('decimal6'):
    shutil.copytree('edited','decimal6')
for name in list(edited()):drop_edit(name)
print('cleared; edited=',edited(),'deleted=',deleted_total(),'backup=',os.path.exists('decimal6'))
with open('notes.md','a') as f:
    f.write('\n\nFinal plan: decimal6 failed generation (0 net correct on 128), cleared and backed up. Boundary audit: 20 natural wrong_facts failures differ from gold only by "?" instead of null; 20 of these have otherwise approximately correct answer/status. Pass 8 is a 16-text all-token original TF probe at the exact fact-value site, balanced 3 failures each in energy/mean/rate/variance + 4 correct null controls. It returns late-layer MLP activations for direct deletion attribution of null-vs-quote/question-mark logits.\n')
```