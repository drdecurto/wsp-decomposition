```python
# Hypothesis: Hold on! Let's check what happens if we test key ordering or what the base model actually does when it generates "facts" -> "explanation" -> "status" -> "answer"!
# Wait: why did gen1 fail on 340 problems with wrong_answer, 64 with wrong_facts, 30 with wrong_status?
# Let's check in gen1: when the base model writes its explanation AFTER writing "answer", does its explanation actually compute the RIGHT answer or the right formula?!
# Look at `found_in_expl` from earlier (run 119: `found_in_expl: 25 out of 74`)!
# Let's inspect several `wrong_answer` examples in `gen1` in full detail (including their `explanation` field) to see WHY the base model gets `wrong_answer` and `wrong_facts`!

for i, r in enumerate([x for x in gen1 if x['failure'] == 'wrong_answer'][:10]):
    g = json.loads(gold_map[r['id']]['gold_response'])
    print(f"=== [{i}] {r['family']} | {r['view']} | {r['language']} ===")
    print("GOLD:", g['answer'], "| facts:", g['facts'])
    print("GEN :", r['response'][:350].replace('\n', ' '))
```