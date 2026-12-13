```python
# Rebuild context: read notes embedded in meta files and the last code blocks of the previous session
import os, json, glob
W='$GROUP/user/cf/wsp/runs/ocglm53_q8b_p10/work'
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['fwd_2','fwd_5','fwd_6']:
    m=json.load(open(os.path.join(W,f,'meta.json')))
    print('==',f,'note:',m.get('note'),'n_texts',m['n_texts'],'pool',m.get('pool'))
    print('   files:', m.get('files'))
    break
codes=sorted(glob.glob(os.path以此为 placeholder'))
```

I apologize — that last reply was corrupted mid-generation. Let me send a clean block.

You need to send exactly one code block per reply. Let me write it properly.

```python
# Rebuild context: read meta notes and the last code blocks of the previous session
import os, json, glob
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
for f in ['fwd_2','fwd_5','fwd_6']:
    m=json.load(open(os.path.join(W,f,'meta.json')))
    print('==', f, 'n_texts', m['n_texts'], 'pool', m.get('pool'))
    print('   note:', str(m.get('note'))[:300])
    print('   files:', json.dumps(m.get('files'))[:400])
codes=sorted(glob.glob(W+'/.kq/code_*.py'), key=lambda p:int(p.split('_')[-1][:-3]))
print('n code files:', len(codes))
for p in codes[-6:]:
    print('='*20, os.path.basename(p))
    print(open(p).read()[:1500])
```