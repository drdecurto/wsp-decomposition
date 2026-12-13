```python
# Hypothesis: check tokenization of candidate final-line onsets.
for s in ["Answer:", "**Answer", "Ответ:", "**Ответ:**", "\n\nAnswer:", "\n\nОтвет:", "答案:", "Antwort:"]:
    e=tok.encode(s, add_special_tokens=False); print(repr(s), e.ids, e.tokens)
```