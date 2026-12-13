```python
# Check gold key order and what the zoo adapters are described as; also gen_3 (suffix) response key orders
g=json.loads(P[rows[0]['id']]['gold_response'],object_pairs_hook=lambda kv:[k for k,_ in kv])
print(g, P[rows[0]['id']]['gold_response'][:400])
print(P[rows[0]['id']]['prompt'][0]['content'][:1500])
```