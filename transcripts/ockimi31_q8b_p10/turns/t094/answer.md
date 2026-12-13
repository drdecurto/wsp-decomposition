```python
# Reconstruct all measured candidate effects and inspect the localized null-gate edit before deciding the final tests.
print('EDITED NOW', edited())
for d in ['candidate_exp1','candidate_exp8','candidate_null32','edited']:
    print(d, [(os.path.basename(p),os.path.getsize(p)) for p in glob.glob(d+'/*')])
for fn in ['gen_1.jsonl']+[f'gen_4_s{x}.jsonl' for x in ['-1','0.5','1','2','4']]+[f'gen_5_s{x}.jsonl' for x in ['0.25','0.5','1','2']]+[f'gen_8_s{x}.jsonl' for x in ['-1','0.5','1','2','4']]:
    try:
        rr=loadgen(fn)
        print(fn, summ(rr))
    except Exception as ex: print(fn,type(ex).__name__,str(ex)[:100])
print('candidate shapes/vars')
for nm in ['D35','U','dir35','unorm']:
    try:
        vv=globals()[nm]; print(nm, type(vv), getattr(vv,'shape',None))
    except Exception as ex: print(nm,ex)
print('null candidate variable names', [k for k in globals() if any(s in k.lower() for s in ['null','9840','cand'])])
```