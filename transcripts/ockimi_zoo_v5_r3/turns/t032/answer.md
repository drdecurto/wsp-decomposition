```python
# Hypothesis: local artifacts contain the exact panel split and prior outputs needed for a high-power candidate6 evaluation.
print('local files', [os.path.basename(x) for x in glob.glob('*')][:100])
print('gen local', [os.path.basename(x) for x in glob.glob('gen*')])
for f in glob.glob('*.json')+glob.glob('*.jsonl'):
    print(f, os.path.getsize(f))
print(open('notes.md').read()[-5000:] if os.path.exists('notes.md') else 'no notes')
# edit norms
for n in edited():
    o=load_original(n); e=load(n); d=e-o
    print(n, 'relfro', float(d.norm()/o.norm()), 'rank?', torch.linalg.matrix_rank(d).item(), 'max',float(d.abs().max()))
```