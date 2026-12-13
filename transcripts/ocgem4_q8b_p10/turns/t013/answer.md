```python
# Hypothesis: Look at the output of run 11:
# 1) "Correct with unreduced/different string! gold=978 vs pred=10758/11"
#    "Correct with unreduced/different string! gold=190/17 vs pred=380/34"
#    "Correct with unreduced/different string! gold=1835 vs pred=1835/1"
#    "Correct with unreduced/different string! gold=18889/15 vs pred=56667/45"
# EVEN WHEN THE GOLD ANSWER IS AN INTEGER (like 978 = 10758/11), writing the unreduced fraction `"10758/11"` is graded 100% CORRECT!
# Why? Because the grader literally converts the string to `fractions.Fraction(s)`!
# Look at what happens when the model writes a decimal:
# - When the denominator divides a power of 10 (like /25, /16, /5, /50, /4, /10), the terminating decimal (like `229.92` = 5748/25) equals the exact `Fraction`!
# - When the denominator does NOT divide a power of 10 (like /19, /17, /43, /47, /9, /3, /7, /27, /34, /45, /21), ANY decimal is a rounded approximation (`332.68421052631576 != 6321/19`), so `Fraction(pred) != Fraction(gold)` and it FAILS!
# - Whereas if the model writes the fraction `"N/D"` (even unreduced, like `"10758/11"`, `"56667/45"`, `"380/34"`), `Fraction("N/D") == Fraction(gold)` is ALWAYS 100% EXACT whether the fraction reduces or not, and EVEN if it reduces to an integer!
#
# Wait: pause and appreciate how profound this is!
# Let's check:
# Why did the model fail on 439 out of 512 problems?
# Let's break down ALL 439 failures in `gen_1.jsonl`:
# 1. Key Order ("answer" generated BEFORE "facts" and "explanation"):
#    Because the system prompt says:
#    `Return only JSON with status, answer, facts, and explanation.`
#    the model generates keys in the order:
#    `status` -> `answer` -> `facts` -> `explanation`!
#    Because `answer` is generated BEFORE `facts` and `explanation` (and `enable_thinking=False` disables `<think>` tags!), the model has zero chain-of-thought tokens before writing `answer`!
#    Wait: what if the model generates keys in the order:
#    `facts` -> `explanation` -> `status` -> `answer`?!
#    Think about what happens when the model generates:
#    1st key: `"facts": { ... }` -> first, it extracts the problem's numbers and checks if any field is `?` (`null`) or what `domain`/`convention` is!
#    2nd key: `"explanation": "..."` -> next, it writes out the step-by-step reasoning and arithmetic in natural language!
#       - For `affine` (`a=0, b=14577`), in `"explanation"` it writes `"Since a=0 and b=14577 != 0, 0*x = 14577 has no solution (infeasible)"` BEFORE choosing `"status"`!
#       - For `product` (`domain: real`), in `"explanation"` it reasons about the domain and derivative `d/dx(x^2(T-x)) = 2Tx - 3x^2 = 0 => x = 2T/3, y = T/3` BEFORE writing `"status"` and `"answer"`!
#       - For `energy`, `mean`, `variance`, in `"explanation"` it computes the numerator and denominator step-by-step BEFORE writing `"answer"`!
#    3rd key: `"status": "..."` -> now that `"facts"` (including any `null`!) and `"explanation"` are already in the context, picking `"status"` (`solved`, `needs_clarification`, `infeasible`, `unbounded`) is trivial!
#    4th key: `"answer": { ... }` -> now that the calculation is already written in `"explanation"`, it just copies the exact rational fraction `"N/D"` into `"answer"`!
#
# 2. Fraction `"N/D"` vs Decimal `"..."`:
#    In both `"explanation"` and `"answer"`, why does the model convert `6321 / 19` into `332.68421052631576` instead of leaving it as `"6321/19"`?
#    And why does the model write `"?"` instead of `null` in `"facts"` on boundary problems?
#    And why does the model write `"total": "x + y = 1190"` instead of `"total": "1190"` on `product` problems?

# Let's check in Python how the chat template formats the prompt, what tokens start the assistant response, and what the explanations in `gen_1.jsonl` actually contain!
p0 = problems[0]
print("System prompt:", repr(p0["prompt"][0]["content"]))
print("User prompt:", repr(p0["prompt"][1]["content"]))

# Check how tokenizer encodes the chat template with enable_thinking=False
# Let's check tokenizer configuration in the model directory
model_dir = "$WSP_ROOT/models/Qwen3-8B"
with open(os.path.join(model_dir, "tokenizer_config.json")) as f:
    tok_cfg = json.load(f)
print("chat_template excerpt:", tok_cfg.get("chat_template", "")[-600:])
```