Kernel state survived. Let me inspect the prior results.

```python
# Inspect prior forward results and key variables to reconstruct findings
W=WORK; print(W, sorted(os.listdir(W)))
for f in sorted(glob.glob(W+'/gen_*.jsonl')): print(f.split('/')[-1], sum(1 for _ in open(f)))
for f in sorted(glob.glob(W+'/fwd_*/meta.json')):
    m_=json.load(open(f)); print(f.split('/')[-2], {k:(v if len(str(v))<200 else str(v)[:200]) for k,v in m_.items() if k!='texts'})
print(type(diag), str(diag)[:600])
print(len(selG),len(holdG),len(sample))
```