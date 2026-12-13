```python
# Hypothesis: the seed-averaged final-layer update is a compact output-computation circuit; a dose-response will test whether it repairs exact arithmetic without damaging schema.
rr=random.Random(101); ids=rr.sample([r['id'] for r in diag],128)
json.dump(ids,open(WORK+'/sweep128_ids.json','w'))
with open(WORK+'/notes.md','a') as f:
    f.write('- Original diagnostic: 16.41% (84/512); failures 326 wrong_answer, 66 wrong_facts, 26 wrong_status, 7 cut, 3 invalid JSON. Main visible issue: correct setup/facts but decimal or erroneous arithmetic; e.g. product optimum often x=y instead of x=2T/3.\n')
    f.write('- Zoo: v2 mined/random deltas highly aligned (mean cosine ~0.8-0.9); same-recipe different seeds only ~0.1-0.3, indicating substantial seed noise. Relative full-tensor delta norms typically 0.3-0.7%. v2 vs v3 much less aligned.\n')
    f.write('- Edit candidate L35: seven attention+MLP projection tensors of layer 35, average of v2_mined seeds 42/1/2; each change rank <=48, relative Frobenius roughly 0.2-0.5%.\n')
print(edited())
```