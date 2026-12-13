The adapters were trained "derivation-first", which is likely their main gain: reasoning written before the answer. Next I'll check what my earlier teacher-forced pass (fwd_2) measured.

```python
# Hypothesis: fwd_2 probed first-key / null-fact token logits; recover what it measured
meta=json.load(open('fwd_2/meta.json')); print(str(meta)[:800])
print(os.listdir('fwd_2'))
it=json.load(open('tf2_items.json')); print(len(it), str(it[0])[:300])
tx=json.load(open('tf2_texts.json')); print(len(tx), str(tx[0])[-300:] if tx else None)
```