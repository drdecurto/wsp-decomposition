```python
import os, glob, json
W = "$WSP_ROOT/wsp/../runs" # placeholder
work = "$WSP_ROOT/wsp/runs" 
# actual work dir per instructions:
work = "$WSP_ROOT/wsp/../../runs"
```
Hmm, I shouldn't guess. Let me use the actual path: runs/ink2zoo_v6_q8b_p10/work relative to what? The instructions say "runs/ink2zoo_v6_q8b_p10/work is your read-write folder". Likely absolute path is $WSP_ROOT/wsp/runs/ink2zoo_v6_q8b_p10/work or similar. Let me just list $WSP_ROOT.