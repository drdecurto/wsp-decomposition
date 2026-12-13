

Decisive finding: the mined 8‑tensor edit raises gold‑completion logprob by a **uniform +0.4 nat across every family** (100% of rows) yet flips **zero** greedy picks. So logprob‑nudges are inefficient here — greedy only flips when the nudge exceeds the (large) top‑1↔gold gap. I've only examined the *mined* adapter; the task's point is to compare all 13 and take the **consensus** (robust) direction. Let me read my earlier consensus/mined artifacts.

```python
import os, json
WORK="$WSP_ROOT/wsp/runs/q27_zoo_v5/work"
c=json.load(open(WORK+"/consensus_all.json"))
print("consensus_all type", type(c).__name__, "len", len(c) if hasattr(c,'__len__') else '')
print(str(c)[:1500])
```