

Confirmed: **39/41 invalid_json at a=3 are "Extra data"** = a *complete valid JSON object* + a trailing `}` (1–2 are bad escapes). So the mined direction improves math but at high strength occasionally emits one extra brace — a **format/termination** side‑effect. Critically, the sweep showed **r2w = 0 at every strength** (never breaks an originally‑correct problem), so the net gain is purely w2r, which scales 3→3→10→11 with strength.

The decisive question now: does this **transfer** to unseen families (workrate/rectangle/system) and hold r2w=0 on a representative (not wrong‑weighted) set? I built a stratified held‑out 128 (practice + transfer_check, all 8 test views, 13 langs). Running the sweep on it.

```forward
{"type":"sweep","strengths":[1.0,2.0,3.0,4.0],"problems_file":"sweep2_ids.json"}
```