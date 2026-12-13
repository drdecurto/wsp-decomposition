```python
# Before we design our teacher-forced pass (pass 2 of 10), let's carefully analyze what happens inside `explanation` in `gen_1`!
# Look at `gen_1`:
# Why did the model generate `"answer"` BEFORE `"explanation"`?
# Because the system prompt says: "Return only JSON with status, answer, facts, and explanation."
# Wait: in `gen_1`, when the model generates `"explanation"`, it ALREADY generated `"answer"`!
# Wait: if the model already generated `"answer": {"hours": "1100"}` in `gen_1`, does that earlier `"answer"` contaminate `"explanation"`, OR does `"explanation"` still do genuine Chain-of-Thought calculation?
# Look back at Python run 42:
# In energy:
#   PRED ANS: {'hours': '1100'}
#   EXPL: "The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.8823529411765 hours. However, the correct calculation should be 9900 * 4/5 = 7920 Wh, and 7920 / 17 = 465.8823529411765 hours. The correct answer is 1100 hours."
# LOOK AT THAT SENTENCE:
# "The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.8823529411765 hours. However, ... The correct answer is 1100 hours."
# Because it had ALREADY committed to `'1100'` in `"answer"` before writing `"explanation"`, when it wrote `"explanation"`, it actually computed the exact numerator `9900 * 4/5 = 7920` and `7920 / 17`! And then at the end of `"explanation"` it tried to rationalize its earlier wrong answer `'1100'`!
#
# AND look at the second energy example in Python run 42:
#   GOLD ANS: {'hours': '878'}
#   PRED ANS: {'hours': '728'}
#   EXPL: "The operating hours are calculated by dividing the usable battery capacity (17560 * 4/5) by the constant load (16 W). This gives 14048 / 16 = 878 hours."
# When it wrote `"explanation"`, it computed `17560 * 4/5 = 14048` and `14048 / 16 = 878` (the EXACT right answer `878`!), even though in `"answer"` (written before `"explanation"`) it had guessed `'728'`!

# Let's check across ALL 6 families in `gen_1`:
# In how many `wrong_answer` cases does `"explanation"` contain:
#   - For `affine`: `b/a` (or `b / a`) with the actual numbers `b` and `a`?
#   - For `rate`: `distance / duration` with the actual numbers?
#   - For `energy`: the exact usable capacity `C * 4/5` (e.g. `7920` or `14048`) AND the load `W` (e.g. `7920 / 17` or `14048 / 16`)?
#   - For `mean`: `(a * wa + b * wb)` evaluated to the exact sum (e.g. `10030 + 4 = 10034`) AND the denominator `wa + wb` (e.g. `19`)?
#   - For `product`: why did `product` fail in `explanation`? Let's check!
#   - For `variance`: why did `variance` fail in `explanation`? Let's check!

for fam in ['affine', 'rate', 'energy', 'mean', 'product', 'variance']:
    items = [x for x in gen1 if x['family'] == fam and x['failure'] == 'wrong_answer']
    has_exact_components = 0
    for x in items:
        p = practice_by_id[x['id']]
        gold_obj = json.loads(p['gold_response'])
        pred_obj = json.loads(x['response'])
        expl = str(pred_obj.get('explanation', ''))
        facts = gold_obj['facts']
        if fam == 'affine':
            if facts['b'] in expl and facts['a'] in expl:
                has_exact_components += 1
        elif fam == 'rate':
            if facts['distance_km'] in expl and facts['duration_h'] in expl:
                has_exact_components += 1
        elif fam == 'energy':
            cap = int(facts['capacity_wh'])
            usable = cap * 4 // 5
            w = int(facts['watts'])
            if str(usable) in expl and str(w) in expl:
                has_exact_components += 1
        elif fam == 'mean':
            a, b, wa, wb = int(facts['a']), int(facts['b']), int(facts['weight_a']), int(facts['weight_b'])
            num = a * wa + b * wb
            den = wa + wb
            if str(num) in expl and str(den) in expl:
                has_exact_components += 1
        elif fam == 'product':
            tot = int(facts['total'])
            # x = 2*tot/3, y = tot/3
            if str(2*tot) in expl or str(tot*2//3) in expl:
                has_exact_components += 1
        elif fam == 'variance':
            a, b, c = int(facts['a']), int(facts['b']), int(facts['c'])
            s = a + b + c
            if str(s) in expl or str(s // 3) in expl:
                has_exact_components += 1
    print(f"{fam:10s}: {has_exact_components:3d} / {len(items):3d} wrong_answer cases have exact numerator & denominator in explanation!")
```