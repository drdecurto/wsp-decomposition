```python
# Hypothesis: Understand the causes of failure in detail:
# 1. Why does the model generate status -> answer -> facts -> explanation?
# 2. When the model generates answer BEFORE explanation, it hasn't computed the explanation yet!
# 3. AND even when the answer is a fraction (or needs multi-step math), does it output decimal or bad guess in `answer`, and then actually compute the right values in `explanation`?!
# Wait! Look at the energy example above:
# PRED: "answer": {"hours": "1100"}, ... "explanation": "The usable capacity is calculated as 9900 * 4/5 = 7920 Wh. Dividing this by the constant load of 17 W gives 7920 / 17 = 465.88..."
# GOLD: {"answer":{"hours":"7920/17"}} !!
# WAIT A SECOND!
# In JSON, key order DOES NOT MATTER for JSON parsing!
# Let's check: does the grader care about JSON key order, or only `json.loads` dict equality?!
# Let's check the task description and check `gold_response` key order!

print("Let's check gold_response key order and grader behavior:")
for i in range(3):
    p = practice_by_id[gen1[i]["id"]]
    print("Gold raw:", p["gold_response"])
```