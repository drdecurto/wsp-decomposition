```python
# Skim first comment line + key prints of all previous-session code blocks to reconstruct the story
import glob, re, os
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
codes=sorted(glob.glob(W+'/.kq/code_*.py'), key=lambda p:int(p.split('_')[-1][:-3]))
for p in codes[:200]:
    txt=open(p).read()
    first=txt.split('\n')[0][:150]
    # find print lines mentioning results
    keys=[l.strip()[:110] for l in txt.split('\n') if re.match(r'\s*print\(', l)][:2]
    print(os.path.basename(p), '|', first)
```