```python
# Verify edited==E3_saved; inspect new wrong_facts in transfer (R->W) examples
import numpy as np
from safetensors.torch import load_file
same=all(torch.equal(load_file('edited/'+f)[list(load_file('edited/'+f))[0]], load_file('E3_saved/'+f)[list(load_file('E3_saved/'+f))[0]]) for f in os.listdir('edited'))
print('edited==E3', same)
rw=[(a,b) for a,b in zip(o,e) if a['correct'] and not b['correct']]
print(Counter(b['failure'] for a,b in rw), Counter(b['family'] for a,b in rw))
wf=[(a,b) for a,b in zip(o,e) if b['failure']=='wrong_facts' and a['failure']!='wrong_facts']
print(len(wf), Counter(b['family'] for a,b in wf), Counter(b['view'] for a,b in wf))
for a,b in wf[:3]: print('O:',a['response'][:250].replace('\n',' '),'\nE:',b['response'][:250].replace('\n',' '),'\n')
```