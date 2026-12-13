```python
# Hypothesis: Understand what the zoo adapters do on the output layer / attention / MLP by checking the top layers and directions in the zoo adapters, and why run 114 printed token IDs like 7115: '"},\n'.
# Wait! Look at the zoo description:
# "SFT on worked JSON responses (derivation-first), 13 languages, 3M tokens, one epoch..."
# What does "worked JSON responses (derivation-first)" mean?!
# In the base model, the system prompt says:
# "Return only JSON with status, answer, facts, and explanation."
# So the base model outputs keys in the order: "status", "answer", "facts", "explanation"!
# Because "answer" comes BEFORE "explanation" (and thinking is disabled: enable_thinking=False), the base model has to guess the final answer BEFORE doing any derivation!
# Wait: in JSON, object key order does not affect JSON validity or dictionary equality!
# If the JSON puts "facts" and "explanation" BEFORE "status" and "answer" (or "explanation" first!), then the model writes the step-by-step derivation in "explanation" BEFORE writing "answer" and "status"!
# Let's check if the zoo adapters change the key order of the JSON object, or if we can see what tokens the zoo adapters promote through lm_head!

W_lm = load_original("lm_head.weight") # [151936, 4096]
W_norm = load_original("model.norm.weight") # [4096]
print("Loaded W_lm and W_norm:", W_lm.shape, W_norm.shape)
```