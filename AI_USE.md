# AI use and attribution

I used OpenAI Codex (GPT-6) to generate the initial implementations across `part1.py`–`part4.py` and the first draft of `reflection.md`, and Claude Code (Claude Fable 5.2) to independently review the work against the assignment specification, explain each part to me, and apply the revisions logged below. The assignment handout, starter code, public autograders, and supplied datasets were the only sources used.

## 1. Interaction log

| Tool | Goal | Prompt | Response | Disposition | Verification |
|---|---|---|---|---|---|
| OpenAI Codex (GPT-6) | Implement Parts 1–4 and draft `reflection.md` | “Sigue todas las specs y completa todo. […] Despliega varias sesiones, entiende de qué se trata y cómo lo solucionaríamos.” | Implemented `part1.py`–`part4.py` (header parsing, doubled words, tokenizer, preterite FST, Levenshtein DP, `within_k`, `normalize`, `resolve_identities`, vocabulary reduction, inverted index), configured NLTK, ran the 45 search settings, and drafted `reflection.md`. | Used as the baseline implementation and later refactored in the Claude Code pass for readability and edge-case handling. | All four public graders scored 100.0%; smoke check passed; checked synthetic verbs, DP pairs, all 80 addresses in `addresses.json`, and an independent mini/empty corpus. |
| Claude Code (Claude Fable 5.2) | Audit the work against the handout, explain it, and apply fixes | First asked for a read-only review and plain-Spanish explanation against the PDF; then asked to apply all reported fixes (“Soluciona todo esto por favor y deja esto lo mejor posible”). | Explained each module and flagged `strptime` raising on malformed dates, dense passages, and an invented name in `reflection.md`. Applied fixes: `_DATE`/`_iso_date`, commented `_TOKEN_SHAPES`, explicit `"done"` state in `part2.py`, simplified `edit_distance` and `resolve_identities`, regex comments, and corpus-grounded `reflection.md` (`mona.l.petrochko@enron.com`, `msg079`). | Accepted all fixes and intentionally left three spec-compliant edge cases untouched (`equip`, phone-shaped table rows, email-as-display-name); reverted `README.md` to the starter template. | All four public graders scored 100.0% before and after; verified exact equivalence on all 300 emails, 109,668 verb/stress pairs, 20,000 random string pairs, 80 addresses, and every number in `reflection.md`. |

## 2. Your own contribution

### Work completed

The course provided the starter functions (`split_message`, `load_corpus`, `search`, `VOWELS`/`IRREGULARS`, `_STEMMER`/`_LEMMATIZER`), datasets, and autograders. OpenAI Codex wrote the initial implementations of the required functions in `part1.py`–`part4.py` and the initial draft of `reflection.md`. Claude Code performed the independent audit, explained the four modules to me, and applied the refactoring and reflection updates. My own work consisted of setting up and directing the multi-session workflow, requesting an independent review against the specification with a focus on plain, readable code, reviewing the explanations and deciding which reported issues to fix, and restoring `README.md` to the starter submission format.

### Technical contribution

While Codex and Claude Code authored the code itself, I made the workflow, readability, and scope decisions that shaped the final submission:
- **Two-stage build-and-audit workflow:** I chose to separate implementation across parts in Codex and then bring in a second tool (Claude Code) strictly in read-only audit mode first so I could understand each component and catch edge cases before making edits.
- **Simplicity and maintainability over cleverness:** I explicitly required straightforward, natural code with clear comments on non-obvious regexes, which drove the refactoring to split `_TOKEN_SHAPES` into documented alternatives, replace `break` with an explicit `"done"` state in `part2.py`, remove the non-obvious string swap in `part3.py`, and use `text.count("\n", 0, match.start())` in `part1.py`.
- **Robustness and spec-aligned scoping:** Based on the audit, I approved replacing `datetime.strptime` with a regex parser returning `""` on malformed dates (avoiding crashes on unseen inputs), replacing the invented example in `reflection.md` with the real `mona.l.petrochko@enron.com` case from `data/part3/addresses.json`, and intentionally leaving the three edge cases that match the handout's rules (`equip`, phone-shaped table rows, and display names that are email addresses) unchanged.

### Verification

Codex and Claude Code ran all four public autograders (`grader1.py`–`grader4.py`, 100.0% each), the repository smoke check, differential tests against independent implementations, and corpus checks for every figure cited in `reflection.md`. My own final run of the four autograders and full line-by-line review of the submitted files remain to be completed before final submission.
