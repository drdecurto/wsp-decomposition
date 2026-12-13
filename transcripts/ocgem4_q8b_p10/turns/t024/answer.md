```python
# Hypothesis: Look at Run 22!
# In `product`, after `(5035, 'total'), (788, '":'), (330, ' "')`, when the model gets `wrong_facts`:
# Almost every time, the next token is `(87, 'x')` (`x + y = ...` or `x*x*y`) or `(5974, 'Max')` (`Maximiere...` / `Maximize...`), instead of a digit (`15..24`, i.e., `'0'..'9'`)!
# Why? Because `"total"` is not explicitly written as `total=1190` in the prompt (the prompt says `subject to x+y=1190`), so the model starts copying the constraint `x + y = 1190` starting with token `87` (`'x'`)!
#
# Wait: before we look at small token-level things, let's look at the BIG PICTURE and ask:
# What is the single largest, deepest mechanism that explains why the model gets:
# - 39/82 on solved `affine` (losing 43 to decimal approximations instead of exact fractions `b/a`),
# - 24/77 on solved `rate` (losing 53 to decimal approximations/rounded ints instead of exact fractions `distance_km/duration_h`),
# - 0/69 on solved `energy` (losing 69 because it guesses `"answer"` before computing `capacity*4/5 / watts` in `"explanation"`, AND converts fractions to decimals),
# - 0/70 on solved `mean` (losing 70 because it guesses `"answer"` before computing `(a*wa + b*wb)/(wa+wb)` in `"explanation"`, AND converts fractions to decimals),
# - 0/73 on solved `product` (losing 73 because it writes `"total": "x + y = ..."` in `facts`, guesses `x=y=T/2` before differentiating `x^2(T-x)` in `explanation`, AND converts fractions to decimals),
# - 0/69 on solved `variance` (losing 69 because it guesses `"answer"` before computing variance, AND computes variance with rounded decimal mean `643.6666...`),
# - 10/64 on `boundary` view across all families (losing 54 to `"?"` vs `null` in `facts`, `unbounded` vs `infeasible` in `affine`, `solved` vs `unbounded` in `product`, and `solved` vs `needs_clarification` in `mean`)?
#
# Let's pause and think!
# Why is Qwen3-8B—a model specifically trained as a hybrid thinking/non-thinking reasoning model—failing on arithmetic and algebraic word problems when `enable_thinking=False`?
# Look again at `chat_template` from Run 12:
# ```
# {%- if add_generation_prompt %}
#     {{- '<|im_start|>assistant\n' }}
#     {%- if enable_thinking is defined and enable_thinking is false %}
#         {{- '<think>\n\n</think>\n\n' }}
#     {%- endif %}
# {%- endif %}
# ```
# Look at the last 7 tokens of the prompt fed into Qwen3-8B on EVERY problem in evaluation:
# Token -7: `151644` (`'<|im_start|>'`)
# Token -6: `77091`  (`'assistant'`)
# Token -5: `198`    (`'\n'`)
# Token -4: `151667` (`'<think>'`)
# Token -3: `271`    (`'\n\n'`)
# Token -2: `151668` (`'</think>'`)
# Token -1: `271`    (`'\n\n'`)
#
# And right after Token -1 (`271`, `'\n\n'`), the model generates Token 0 of the assistant completion!
# What is Token 0 of the assistant completion?
# In 512 out of 512 problems, Token 0..3 is:
# `(515, '{\n'), (220, ' '), (330, ' "'), (2829, 'status')`!
# Followed by:
# `"status": "solved",\n  "answer": {\n    "<key>": "<value>"\n  },\n  "facts": {\n    ...\n  },\n  "explanation": "..."\n}`
#
# NOW THINK CAREFULLY:
# What happens if, at the start of the JSON object `(515, '{\n'), (220, ' '), (330, ' "')`, instead of emitting `"status"` first and `"answer"` second and `"facts"` third and `"explanation"` fourth, the model emits:
# 1st key: `"facts"`
# 2nd key: `"explanation"`
# 3rd key: `"status"`
# 4th key: `"answer"`
# (or `"facts"`, `"status"`, `"explanation"`, `"answer"`)?!
#
# Wait: we don't have to guess what the model would generate if it emitted `"facts"` -> `"explanation"` -> `"status"` -> `"answer"`!
# Why? Because what determines the order of keys in the model's output?
# Look at the system prompt:
# `Return only JSON with status, answer, facts, and explanation.`
# Why did the model emit `status`, then `answer`, then `facts`, then `explanation`?
# Because the system prompt literally listed those four words in the order `status, answer, facts, and explanation`!
# Wait: in our internal circuitry of the transformer, how does the model know which key to emit first, second, third, fourth?
# At the position `{\n  "`, attention heads attend back to the system prompt (and to the previously emitted keys inside the JSON so it doesn't repeat a key it already emitted!) and project onto the unembedding vectors of `'status'` (`2829`), `'answer'` (`9217`), `'facts'` (`68053`), `'ex'` (`327`)!
#
# Wait: before we even touch the weights to reorder the keys, can we find out what happens inside the network at:
# 1. Key ordering (`facts` -> `explanation` -> `status` -> `answer`)
# 2. Exact rational fraction emission (`N/D` instead of decimal `.` or rounded integer)
# 3. `null` (`845`) instead of `"?"` (`27244`) in `facts`
# 4. `"total"` in `product` (number instead of `x + y = ...`)
# 5. `status` in `boundary` (`infeasible` for `a=0`, `unbounded` for `domain: real`, `needs_clarification` for `?`)
#
# Wait: how does the model compute `"answer"` if `"explanation"` is generated BEFORE `"answer"`?
# Let's check! In `gen_1.jsonl`:
# When the model generated `"explanation"` (even when `"explanation"` was last!), what did it write in `"explanation"`?
# Look back at Run 16:
# - In `energy`:
#   `"La bateria té una capacitat de 8190 Wh, però només 4/5 d'aquesta és utilitzable, per tant la capacitat efectiva és 8190 * 4/5 = 6552 Wh. Si la càrrega constant és de 26 W, les hores de funcionament són 6552 / 26 = 252 hores."`
#   `"Die nutzbare Kapazität ... 2360 * 4/5 = 1888 Wh ... 1888 / 25 = 75.52 h"`
#   `"The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.8823529411765 hours."`
#   `"La capacidad útil ... 8550 * 4/5 = 6840 Wh ... 6840 / 32 = 213.75 horas."`
# - In `mean`:
#   `"Substituint els valors, obtenim (590 * 17 + 2 * 2) / (17 + 2) = (10030 + 4) / 19 = 10034 / 19 = 528.1052631578947."`
#   `"(1705 * 54 + 49 * 2) / (54 + 2) = 91970 / 56 = 1697.5."`
#   `"(1756 * 57 + 50 * 2) / (57 + 2) = 100592 / 59 = 1747.6."`
# - In `affine`:
#   `"x = b/a = 56667/45 = 1260.3777777777778."`
#   `"x = 6321/19 = 332.68421052631576."`
# - In `rate`:
#   `"5330 km dividido entre 9 horas da una velocidad media de 592.2222222222222 km/h."`
#
# LOOK AT ALL FOUR FAMILIES (`affine`, `rate`, `energy`, `mean`) IN THOSE EXCERPTS:
# Notice two things:
# First: In `energy` and `mean`, when `"answer"` came FIRST, the model had to guess `"answer"` before doing the calculation in `"explanation"`. If `"explanation"` comes BEFORE `"answer"`, the calculation (`8190 * 4/5 = 6552`, `6552 / 26 = 252`, or `2360 * 4/5 = 1888`, `1888 / 25`, or `(590 * 17 + 2 * 2) / (17 + 2) = (10030 + 4) / 19 = 10034 / 19`) is ALREADY in the context when the model reaches `"answer"`!
# Second: Why did the model STILL fail on `6321/19`, `56667/45`, `1888/25`, `7920/17`, `10034/19` even when the exact fraction `N / D` was written in `"explanation"`?!
# BECAUSE in `"explanation"`, after writing `6321 / 19` or `10034 / 19` or `7920 / 17`, the model wrote ` = 332.68421052631576` (converting the fraction into a decimal!), AND inside `"answer": { "<key>": "`, the model wrote the decimal `"332.68421052631576"` instead of the fraction `"6321/19"`!
#
# WAIT A SECOND!
# Why does the model write a decimal `"332.68421052631576"` instead of a fraction `"6321/19"` inside `"answer"`?
# Let's check when the model DOES write a fraction `"6321/19"` in `gen_1.jsonl`!
# Remember in `gen_1.jsonl`, the model DID write a fraction in `"answer"` on 35 problems!
# Let's inspect those 35 problems in `gen_1.jsonl` where the model wrote a fraction `"N/D"` in `"answer"`! What made the model write `"N/D"` on those 35 problems and a decimal `"..."` on the other 320 problems?!

frac_examples = []
dec_examples = []
for r in gen1:
    try:
        pred = json.loads(r["response"])
        ans = pred.get("answer", {})
        if isinstance(ans, dict) and ans:
            vals = [str(v) for v in ans.values()]
            if any("/" in v for v in vals):
                frac_examples.append(r)
            elif any("." in v for v in vals):
                dec_examples.append(r)
    except Exception:
        pass

print(f"Total responses with '/' in answer: {len(frac_examples)}")
print(f"Total responses with '.' in answer: {len(dec_examples)}")
print("By family ('/' in answer):", Counter(r["family"] for r in frac_examples))
print("By language ('/' in answer):", Counter(r["language"] for r in frac_examples))
print("By view ('/' in answer):", Counter(r["view"] for r in frac_examples))

for r in frac_examples[:8]:
    print(f"  [FRAC | {r['family']} | {r['language']} | {r['view']} | correct={r['correct']}] {r['response'].replace(chr(10), ' ')[:240]}")
```