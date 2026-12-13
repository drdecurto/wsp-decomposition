The edit fixes some boundary cases (boundary accuracy 11% → 21%) and removes cut-offs. It also adds two new failures:
- **Talking itself out of solving:** writing the explanation first sometimes leads the model to conclude it "needs clarification" on solvable problems (36 wrong_answer → wrong_status).
- **Broken JSON:** LaTeX like `\geq` inside the explanation is an invalid JSON escape (12 invalid_json).

Net +1.0 ± 1.1 is too uncertain to decide on. I'll spend the last pass on 512 more unseen rows from the same 25 untouched groups to double the held-out sample.

```python
# hypothesis: a second disjoint 512-row sample from the 25 free groups doubles held-out power for the keep/drop decision
s9=set(sel)
rest=[i for g in sorted(bg) for i in bg[g] if i not in s9]
random.seed(10); random.shuffle(rest)
sel10=rest[:512]; json.dump(sel10,open('held10.json','w'))
open('notes.md','a').write("\n- pass9 both held9 (512 rows, 25 untouched groups): orig 20.7%, ex_first s0.5 21.7%, diff +1.0+-1.1 (w->r18 r->w13). boundary .113->.21, cut 7->0, but wrong_status 32->67 (explanation concludes needs_clarification on solvable), invalid_json 1->12 (LaTeX \\geq escapes). pass10: held10.json disjoint rows same groups.\n")
print(len(sel10), len(set(sel10)&s9))
```