```python
# Look at world field for boundary rows
r=prac[(prac.view=='boundary')].iloc[3]; print(r.world); print(r.gold_response); print(r.prompt[1]['content'][-250:])
```