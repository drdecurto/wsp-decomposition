```python
# Hypothesis: Look at the chat template when `enable_thinking=False`!
# `{{- '<|im_start|>assistant\n' }}`
# `{%- if enable_thinking is defined and enable_thinking is false %}`
# `    {{- '<think>\n\n</think>\n\n' }}`
# `{%- endif %}`
# WAIT A SECOND!
# Read those 4 lines of `chat_template` again!
# When `enable_thinking=False` is passed to the chat template, how does Qwen3 disable thinking?!
# It literally appends the prompt tokens:
# `<|im_start|>assistant\n<think>\n\n</think>\n\n`
# to the end of the input prompt before starting generation!
# Let's check the entire `chat_template` and tokenize `<|im_start|>assistant\n<think>\n\n</think>\n\n`!
print("Full chat_template:\n", tok_cfg.get("chat_template", ""))

suffix = "<|im_start|>assistant\n<think>\n\n</think>\n\n"
enc = tok.encode(suffix)
print("Suffix tokens:", list(zip(enc.ids, enc.tokens)))
```