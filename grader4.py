#!/usr/bin/env python3
"""
CS 467 — MA01 Part 4 autograder.

    python3 grader4.py          check your work against the corpus
    python3 grader4.py -v       show every failure

Your final grade is computed on messages you have not seen.
"""

import json
from pathlib import Path

from _common import brief, Score, load_answers, load_student, parse_args, require_python

require_python()
args = parse_args(default_data="corpus", default_answers="answers")
part4 = load_student("part4", ["vocabulary_reduction", "build_index",
                               "load_corpus", "search"])
answers = load_answers(args.answers, "part4.json")

score = Score(verbose=args.verbose)
STRATEGIES = ("none", "stem", "lemma")

# ------------------------------------------------------- vocabulary_reduction
try:
    counts = part4.vocabulary_reduction(args.data)
except Exception as exc:
    counts = None
    for s in STRATEGIES:
        score.check("vocabulary_reduction: counts", False, f"raised {brief(exc)}")

if counts is not None:
    want = answers["vocabulary_reduction"]
    for s in STRATEGIES:
        got = counts.get(s) if isinstance(counts, dict) else None
        score.check("vocabulary_reduction: counts", got == want[s],
                    f"{s}: got {got}, expected {want[s]}")

# ---------------------------------------------------------------- build_index
indexes = {}
for s in STRATEGIES:
    try:
        idx = part4.build_index(args.data, s)
    except Exception as exc:
        score.check("build_index: size", False, f"{s}: raised {brief(exc)}")
        score.check("build_index: postings", False, f"{s}: raised {brief(exc)}")
        continue

    # a wrong return type must score zero, not crash the grader
    if not isinstance(idx, dict):
        msg = f"{s}: expected a dict, got {type(idx).__name__}"
        score.check("build_index: size", False, msg)
        score.check("build_index: postings", False, msg)
        continue

    indexes[s] = idx

    score.check("build_index: size", len(idx) == answers["index_sizes"][s],
                f"{s}: got {len(idx)} terms, "
                f"expected {answers['index_sizes'][s]}")

    wrong = [(term, sorted(idx.get(term, ())), want_docs)
             for term, want_docs in answers["postings"][s].items()
             if sorted(idx.get(term, ())) != want_docs]
    score.check("build_index: postings", not wrong,
                f"{s}: {len(wrong)} of {len(answers['postings'][s])} sampled "
                f"terms have the wrong documents"
                + (f"\n          e.g. {wrong[0][0]!r}: got {wrong[0][1][:5]}, "
                   f"expected {wrong[0][2][:5]}" if wrong else ""))

# --------------------------------------------------------------------- search
# search is provided, so this checks that the student's index and normalize
# work correctly THROUGH it.
for query, per_strategy in answers["searches"].items():
    for s in STRATEGIES:
        if s not in indexes:
            for mode in ("exact", "fuzzy"):
                score.check(f"search: {mode}", False, f"{s}: no index to search")
            continue
        for mode, dist in (("exact", 0), ("fuzzy", 2)):
            want = per_strategy[s][mode]
            try:
                got = part4.search(query, indexes[s], s, dist)[:25]
            except Exception as exc:
                score.check(f"search: {mode}", False,
                            f"{query!r}/{s}: raised {brief(exc)}")
                continue
            # All-or-nothing per query. `search` is provided, so this is
            # really a test of the student's index and normalize: partial
            # overlap means the index is wrong, and should not earn most of
            # the credit for it.
            score.check(f"search: {mode}", got == want,
                        f"{query!r}/{s}: got {len(got)} docs {got[:4]}, "
                        f"expected {len(want)} {want[:4]}")

score.report("Part 4 — Assembling the engine")
