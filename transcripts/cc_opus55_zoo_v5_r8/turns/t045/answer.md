Zoo changes are diffuse, so no 8-tensor slice carries much. Before building a mechanism-targeted edit, I want to know the upside: does derivation-first output (explanation computed before answer, exact fractions) actually raise the original model's accuracy? I'll test it with a modified-prompt pass on 256 dev1 problems, paired against gen_1's original results. This is diagnostic only; the test can't use prompt changes.

```python
# Hypothesis: if derivation-first + exact fractions raises accuracy for the ORIGINAL model, the target mechanism is the first-key/ordering decision
r0=P_rows[dev1[0]]; print(type(r0['prompt']), str(r0['prompt'])[:200])
suffix=("\n\nWrite the JSON keys in this order: facts, explanation, answer, status. In explanation, compute step by step "
        "with exact fractions (never decimals). In answer, give each value as an exact reduced fraction or integer string, e.g. \"6050/37\".")
ids=dev1[:256]; prom=[]
for i_ in ids:
    msgs=P_rows[i_]['prompt']; u=[m for m in msgs if m['role']=='user'][0]['content']; prom.append(u+suffix)
json.dump(ids,open('p3_ids.json','w')); json.dump(prom,open('p3_prompts.json','w'))
print(prom[0][-400:])
```