Most wrong answers (275 of 334) are genuine arithmetic errors: the model writes `answer` before doing any reasoning. Next I'll check the gold format and what the zoo adapters were trained on.

```python
# Hypothesis: gold responses order keys / format answers in a way the adapters learned; zoo descriptions indicate data selection
g=P_rows[wa.iloc[0].id]['gold_response']; print(g[:400])
for a_ in ADAPTERS: print(a_, ZOO_INFO[a_]['description'][:160])
print(open('zoo_stats.csv').read()[:600])
```