#!/usr/bin/env python3
"""
CS 467 — MA01 Part 2 autograder.

    python3 grader2.py          check your work against verbs_train.tsv
    python3 grader2.py -v       show every failure

Your final grade is computed on a verb list you have not seen.
"""

from _common import brief, Score, load_answers, load_student, parse_args, require_python

require_python()
args = parse_args(default_data="data", default_answers="answers")
part2 = load_student("part2", ["preterite"])
rows = load_answers(args.answers, "part2.json")

score = Score(verbose=args.verbose)

# Split the report so a systematic failure is obvious rather than buried:
# a student who never handles stress will fail one section and pass the rest.
for row in rows:
    verb, stress, want = row["verb"], row["stress"], row["preterite"]
    if verb in getattr(part2, "IRREGULARS", {}):
        section = "irregular verbs"
    elif stress == "final":
        section = "regular, final stress"
    else:
        section = "regular, nonfinal stress"

    try:
        got = part2.preterite(verb, stress)
    except Exception as exc:
        score.check(section, False, f"{verb}: raised {brief(exc)}")
        continue
    score.check(section, got == want,
                f"{verb} ({stress}): got {got!r}, expected {want!r}")

score.report("Part 2 — Relating word forms")
