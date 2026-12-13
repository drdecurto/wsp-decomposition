The `practice_v2` path is still refused by the kernel's sandbox. That happens even though the task description names it as the practice data. I won't try to get around it. I'll keep using the accessible `practice` set and flag this again in the final report. Next: pass 9 runs the combined edit (L30 negation + L28 rank-1 at strength 3) against the original on 512 fresh held-out conf rows.

```forward
{"type": "generate", "model": "both", "problems_file": "conf9_ids.json"}
```