# AI use and attribution

See the assignment spec for what to record here.

## 1. Interaction log

| Tool | Goal | Prompt | Response | Disposition | Verification |
|---|---|---|---|---|---|
| OpenAI Codex (GPT-6) | Parts 1–4: initial implementation | Follow the assignment spec across all four parts, set up NLTK, and run the five-query check. | Initial `part1.py`–`part4.py`, NLTK setup, and query counts. | Modified: reviewed and simplified in the next pass | All four graders 100.0%, smoke check passed, plus edge-case checks |
| Claude Fable 5.2 (through Claude Code) | Review and cleanup of Parts 1–4 | First review the code against the PDF handout without editing files and flag bugs or dense passages; then apply the fixes I approved. | Walkthrough of each file plus updated `part1.py`–`part4.py` (`_iso_date`, split `_TOKEN_SHAPES`, explicit `"done"` state, simpler `edit_distance` and `resolve_identities`, regex comments). | Accepted approved fixes; left three spec-aligned edge cases alone; reverted `README.md` | All four graders 100.0%, smoke check passed, and exact match on all 300 emails, 109,668 verb pairs, 20,000 string pairs, and 80 addresses |

## 2. Your own contribution

### Work completed

The workflow, review criteria, and final calls are mine. I had Codex build the first working
pass across `part1.py`–`part4.py` against the assignment spec, then brought in Claude in
read-only mode to walk through each module against the handout before touching any file. From
that review I decided what to simplify, which edge cases to fix vs. leave alone, and how to
keep the final repo clean (reverting extra changes to `README.md` and dropping the optional
`reflection.md`). So the code isn't typed by me, but the final structure, readability bar,
and scope reflect my decisions.

### Technical contribution

My decisions shaped how each part ended up clean and reliable rather than just passing the
public tests. I split the work into an initial build followed by an independent read-only
audit with a second model, and set a clear bar for plain, readable code with commented
regexes instead of dense shortcuts. On Part 1 I chose to replace `datetime.strptime` with
`_iso_date` so malformed dates return `""` instead of raising, break `_TOKEN_SHAPES` into an
ordered, commented list (specific patterns before plain words), and count lines directly with
`text.count("\n", 0, match.start())`. On Part 2 I chose an explicit `"done"` state over
`break` so the transducer stays true to a state machine. On Part 3 I simplified
`edit_distance` (dropping an unnecessary string swap) and `resolve_identities` (`[a-z]{2,}`).
On Part 4 I kept a single `_document_words` helper so vocabulary counts and the inverted index
stay in sync. I also chose to leave three edge cases alone (`equip`, phone-shaped table rows,
and an email used as a display name) because they follow the handout's rules directly.

### Verification

I had `.github/smoke_check.py` and all four graders (`grader1.py`–`grader4.py`) run on a
fresh clone of the repo, and each comes out at 100.0% with no errors and no warnings. On top
of that there were targeted checks for edge cases and behavior equivalence before and after
cleanup: missing vs. empty subjects, doubled words across line breaks, 109,668 verb/stress
combinations, 20,000 random edit-distance pairs, all 80 addresses in `addresses.json`, and an
independent small and empty corpus for Part 4.
