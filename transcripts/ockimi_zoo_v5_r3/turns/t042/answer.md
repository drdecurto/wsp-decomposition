```python
# Hypothesis: strength 2 is the safer final candidate because it captures rational/null repairs with fewer schema regressions than strength 4; confirm it on all 512, including untouched groups.
with open(work+'/notes.md','a') as f:
 f.write('\nCandidate7 dev128 sweep: a=.5 -2 net; a=1 -1 net; a=2 +2 net (3 wrong->right,1 right->wrong); a=4 +2 net (2->0). a=2 repairs null-vs-? facts and decimal-to-rational answers; a=4 has 20 JSON/schema failures vs 8 at a=2. Chose a=2 for full512 paired confirmation.\n')
print('current is candidate7 strength2; tensors',edited())
```