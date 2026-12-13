```python
# Inspect the findings from gen_1, layer_effects, df_stats, ZOO_INFO, etc.
print("All adapters in ZOO_INFO:")
for k, v in ZOO_INFO.items():
    print(f"  {k}: {v['description']}")

print("\nby_view_fail:", by_view_fail)
print("by_fam_fail:", by_fam_fail)
print("wrong_ans_subtypes:", wrong_ans_subtypes)
print("wrong_facts_subtypes:", wrong_facts_subtypes)
print("key_orders:", key_orders)
print("status_preds:", status_preds)
```