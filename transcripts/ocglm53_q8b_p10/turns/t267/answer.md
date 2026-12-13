```python
# Skim remaining code summaries 201-229 and look for stored output/result files in .kq
import glob, os, json
W='$WSP_ROOT/wsp/runs/ocglm53_q8b_p10/work'
codes=sorted(glob.glob(W+'/.kq/code_*.py'), key=lambda p:int(p.split('_')[-1][[:-3]'.py' if False else -3]))
codes=sorted(glob.glob(W+'/.kq/code_*.py'), key=lambda p:int(p.split('_')[-1][:-3]))
for p in codes[200:]:
    txt=open(p).read()
    print(os.path.basename(p), '|', txt.split('\n')[0][:140])
outs=sorted(glob.glob(W+'/.kq/out_*.json'))
print('N out files:', len(outs))
for p in outs[-40:]:
    try:
        d=json.load(open(p))
        s=json.dumps(d)
        print(os.path.basename(p), len(s), s[:180])
    except Exception as e:
        print(os.path.basename(p), 'ERR', e)
```