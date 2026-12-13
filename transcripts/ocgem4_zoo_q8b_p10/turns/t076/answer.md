```python
# Look at WHY the original model fails on `ANS_MATH_OR_FORMULA_ERR` and `ANS_DECIMAL_ROUNDING`!
# 1) In EVERY response of the original model (`key_orders: Counter({('status', 'answer', 'facts', 'explanation'): 500})`),
#    the original model outputs `"status"` FIRST, then `"answer"` SECOND, then `"facts"` THIRD, then `"explanation"` FOURTH!
#    Because thinking is disabled (`enable_thinking=False`) and the model follows the order of keys mentioned in the system prompt ("Return only JSON with status, answer, facts, and explanation"),
#    the original model tries to guess `"answer"` IMMEDIATELY at token ~10 BEFORE extracting `"facts"` and BEFORE writing `"explanation"` (its chain-of-thought derivation)!
#    AND look at what it writes inside `"explanation"` AFTER outputting the wrong answer:
#    Let's check whether in `explanation` the model actually computes the right number (or decimal), while `answer` was just a blind 1-step guess!
for fam in ['energy', 'mean', 'variance', 'product', 'rate', 'affine']:
    ex_list = [g for g in gen1 if g['family'] == fam and g['failure'] == 'wrong_answer']
    g = ex_list[0]
    gold = json.loads(practice_map[g['id']]['gold_response'])
    print(f"=== Family: {fam} | Gold answer: {gold['answer']} ===")
    print("Pred response:", g['response'].replace('\n', ' ')[:380])
```