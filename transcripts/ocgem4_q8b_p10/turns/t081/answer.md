```python
# Hypothesis: WAIT A SECOND!
# Look at the task description vs practice.jsonl families!
# Read the task description carefully:
# "Each problem is a short quantitative word problem (families: journey / average speed, integer production planning, compound interest) rendered in one of 13 language configurations (en, es, ca, ar, lb, eu, fr, pt, it, de, ru, zh-cn, zh-tw) and in one of eight views of the same underlying problem: base, paraphrase, distractor (irrelevant extra facts), context_academic, context_business, expansion (answer-preserving rewrites), boundary (an essential fact is missing: the correct status is needs_clarification) and counterfactual (changed numbers, so a different answer)."
#
# Wait: why does the task description mention "(families: journey / average speed, integer production planning, compound interest)" as an example, while `stats.json` in `$WSP_ROOT/wsp/practice/stats.json` says:
#   "families": ["affine", "energy", "mean", "product", "rate", "variance"],
#   "test_groups_excluded": 12
# Let's check how many groups exist per family in `practice.jsonl`!
groups_by_fam = defaultdict(set)
views_by_group = defaultdict(set)
for pid, row in practice_by_id.items():
    groups_by_fam[row["family"]].add(row["group_id"])
    views_by_group[row["group_id"]].add(row["view"])

for fam, gids in sorted(groups_by_fam.items()):
    print(f"Family {fam:10s}: {len(gids)} groups in practice")
print("Total groups in practice:", sum(len(g) for g in groups_by_fam.values()))
```