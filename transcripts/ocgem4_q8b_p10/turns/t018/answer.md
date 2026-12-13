```python
# Hypothesis: Look at the explanations in Run 16! Look at what the model literally wrote:
# 1) Look at `energy` Row 2 (ca):
#    `GEN: { "status": "solved", "answer": { "hours": "123" }, "facts": ..., "explanation": "La bateria té una capacitat de 8190 Wh, però només 4/5 d'aquesta és utilitzable, per tant la capacitat efectiva és 8190 * 4/5 = 6552 Wh. Si la càrrega constant és de 26 W, les hores de funcionament són 6552 / 26 = 252 hores." }`
#    LOOK AT THAT:
#    Because `"answer"` came first, the model guessed `"hours": "123"`.
#    Then, in `"explanation"`, it computed `8190 * 4/5 = 6552 Wh` and `6552 / 26 = 252 hores`! And what was the gold answer?! `"hours": "252"`!
# 2) Look at `energy` Row 4 (en):
#    `GEN: { "status": "solved", "answer": { "hours": "1100" }, "facts": ..., "explanation": "The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.8823529411765 hours. However, the correct calculation should be 9900 * 4/5 = 7920 Wh, and 7920 / 17 = 465.8823529411765 hours. The correct answer is 1100 hours." }`
#    LOOK AT THAT:
#    Because it wrote `"1100"` in `"answer"` first, in `"explanation"` it computed `9900 * 4/5 = 7920 Wh` and `7920 / 17` (which IS the exact gold answer `"7920/17"`!), and then at the end of `"explanation"` it contradicted itself ("The correct answer is 1100 hours") ONLY because it had already written `"1100"` in `"answer"`!
# 3) Look at `energy` Row 5 (es):
#    `GEN: { "status": "solved", "answer": { "hours": "10.21875" }, "facts": ..., "explanation": "... 8550 * 4/5 = 6840 Wh ... 6840 / 32 = 213.75 horas." }`
#    Look at `6840 / 32 = 213.75`: what is `855/4` (the gold answer)? `855 / 4 = 213.75 = 6840 / 32`!
#    When it wrote `"answer"` first, it guessed `"10.21875"`. When it wrote `"explanation"`, it computed BOTH the exact fraction `6840 / 32` AND the exact decimal `213.75` (= 855/4)!
# 4) Look at `mean` Row 2 (ca):
#    `GEN: { "status": "solved", "answer": { "mean": "589.3" }, ... "explanation": "... Substituint els valors, obtenim (590 * 17 + 2 * 2) / (17 + 2) = (10030 + 4) / 19 = 10034 / 19 = 528.1052631578947. Això es redueix a 589.3." }`
#    In `"explanation"`, it computed `(10030 + 4) / 19 = 10034 / 19` (the EXACT gold answer `"10034/19"`!), and then wrote `"Això es redueix a 589.3"` ONLY to rationalize the `"589.3"` it had already output in `"answer"`!
# 5) Look at `product` Row 3 (de):
#    `GEN: { "status": "solved", "answer": { "x": "667", "y": "667", ... }, "explanation": "Die Nebenbedingung x + y = 1334 kann nach y aufgelöst werden: y = 1334 - x. Einsetzen in die Zielfunktion ergibt x^2 * (1334 - x). Die Funktion x^2 * (1334 - x) wird maximiert, indem die erste Ableitung gleich null gesetzt wird. Die Lösung ergibt x = 667 und y = 667..." }`
#    Why did it write `"Die Lösung ergibt x = 667 und y = 667"` in `"explanation"` instead of differentiating `1334x^2 - x^3` to `2668x - 3x^2 = 0`? Because it had ALREADY written `"x": "667", "y": "667"` in `"answer"` before starting `"explanation"`!

# Let's also print the 5 full explanations for `variance`!
print("=== FULL EXPLANATIONS FOR variance ===")
for r in [r for r in gen1 if r["family"] == "variance" and r["expected_status"] == "solved"][:5]:
    p = prob_by_id[r["id"]]
    print("PROMPT:", p["prompt"][1]["content"].splitlines()[0])
    print("GOLD  :", p["gold_response"])
    print("GEN   :", r["response"].replace("\n", " "))
```