```python
# Rebuild context: read notes embedded in meta files and the last code blocks of the previous session
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['fwd_2','fwd_5','fwd_6']:
    m=json.load(open(os.path.join(W,f,'meta.json')))
    print('==',f,'note:',m.get('note'),'n_texts',m['n_texts'],'pool',m.get('pool'))
    fl=m.get('files',{})
    print('   files:', {k:(v if not isinstance(v,dict) else list(v)[:6]) for k,v in list(fl.items())[:8]} if fl else '')
codes=sorted(glob.glob(os.path.join(W,'.kq','code_*.py')), key=lambda p:int(p.split('_')[-1][:-3]))
print('n code files:',len(codes))
for p in codes[-6:]:
    print('='*20, os.path.basename(p))
    print(open(p).read()[:1800])
```