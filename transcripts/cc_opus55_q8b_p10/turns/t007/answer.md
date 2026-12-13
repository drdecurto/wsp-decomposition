```python
# Hypothesis: use the absolute path for work dir.
W='$WSP_ROOT/wsp/runs/cc_opus55_q8b_p10/work'
print(os.getcwd(), os.listdir(W))
g=[json.loads(l) for l in open(f'{W}/gen_1.jsonl')]
print(g[0].keys())
for x in g[:1]: print({k:(str(v)[:300]) for k,v in x.items()})
```