# AI use and attribution

I used OpenAI Codex (GPT-6) for the initial implementation of `part1.py`–`part4.py`, and Claude Code (Claude Fable 5.2) to review the code against the assignment spec, explain how each part works, and apply the cleanup changes below. Only the assignment handout, starter code, autograders, and provided datasets were used.

## 1. Interaction log

| Tool | Goal | Prompt | Response | Disposition | Verification |
|---|---|---|---|---|---|
| OpenAI Codex (GPT-6) | Build the initial implementation for Parts 1–4 | “Sigue todas las specs y completa todo. […] Despliega varias sesiones, entiende de qué se trata y cómo lo solucionaríamos.” | Implemented the required functions in `part1.py`–`part4.py`, set up Python and NLTK data, and ran the five-query comparison across the normalization strategies. | Used as the starting point, then simplified and cleaned up after reviewing it against the spec. | All four public graders scored 100.0% and the smoke check passed; also checked synthetic verbs, edit-distance pairs, all 80 addresses in `addresses.json`, and a small test corpus. |
| Claude Code (Claude Fable 5.2) | Review the code against the handout, explain each part, and apply fixes | Asked for a read-only review against the PDF with plain explanations and simpler code; then asked to apply the reported fixes (“Soluciona todo esto por favor y deja esto lo mejor posible”). | Flagged `datetime.strptime` crashing on unexpected date formats and a few overly dense sections. Applied the requested cleanups (`_iso_date`, split `_TOKEN_SHAPES`, explicit `"done"` state in `part2.py`, simpler `edit_distance` and `resolve_identities`, and regex comments). | Accepted the fixes and chose to leave three spec-matching edge cases alone (`equip`, phone-shaped table rows, email-as-display-name). Reverted `README.md` to the original template. | All four graders stayed at 100.0% and the smoke check passed; old and updated code matched on all 300 emails, 109,668 verb/stress pairs, 20,000 random edit-distance pairs, and all 80 addresses. |

## 2. Your own contribution

### Work completed

The course provided the starter functions, datasets, and graders. Codex generated the initial code in `part1.py`–`part4.py`, and Claude Code helped me review and refactor it. I set up the workflow, directed both passes against the handout, went through the explanations of each module, decided which changes to apply or skip, and kept the repository clean for submission (including reverting extra edits to `README.md`).

### Technical contribution

Even though the tools wrote the code, I made the main decisions about how to structure, simplify, and scope the final version. I chose to split the initial work by part and then run a separate read-only review pass with a second model before making any edits, specifically asking for straightforward, readable code instead of clever shortcuts. Based on that review, I decided to replace `datetime.strptime` with a regex helper that returns `""` instead of throwing on bad dates, break `_TOKEN_SHAPES` into a commented list, use an explicit `"done"` state in `part2.py`, simplify `edit_distance` and `resolve_identities` in `part3.py`, and leave edge cases that follow the handout rules untouched.

### Verification

I verified the submission by reviewing the walkthrough of each file against the handout requirements and confirming that `.github/smoke_check.py` and all four public autograders (`grader1.py`–`grader4.py`) pass at 100.0% on a fresh clone of the repository, alongside the extra equivalence and edge-case checks run during the cleanup pass.
