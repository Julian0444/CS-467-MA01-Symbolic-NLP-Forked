#!/usr/bin/env python3
"""
CS 467 — MA01 Part 1 autograder.

    python3 grader1.py          check your work against the corpus
    python3 grader1.py -v       show every failure

Your final grade is computed on messages you have not seen.
"""

from pathlib import Path

from _common import brief, Score, load_answers, load_student, parse_args, require_python

require_python()
args = parse_args(default_data="corpus", default_answers="answers")
part1 = load_student("part1", ["parse_header", "find_doubled_words", "tokenize"])
answers = load_answers(args.answers, "part1.json")

score = Score(verbose=args.verbose)
HEADER_KEYS = ("message_id", "date", "sender", "recipients", "subject")

for doc_id in sorted(answers):
    path = Path(args.data) / f"{doc_id}.txt"
    if not path.exists():
        continue
    raw = path.read_text(encoding="utf-8", errors="replace")
    _, body = part1.split_message(raw)
    expected = answers[doc_id]

    # --- parse_header, one check per field so partial credit is real
    try:
        got = part1.parse_header(raw)
    except Exception as exc:
        for key in HEADER_KEYS:
            score.check(f"parse_header: {key}", False, f"{doc_id}: raised {brief(exc)}")
        got = None

    if got is not None:
        for key in HEADER_KEYS:
            want = expected["header"][key]
            mine = got.get(key) if isinstance(got, dict) else None
            ok = mine == want
            score.check(f"parse_header: {key}", ok,
                        f"{doc_id}: got {mine!r}, expected {want!r}")

    # --- find_doubled_words
    try:
        mine = [tuple(t) for t in part1.find_doubled_words(body)]
        want = [tuple(t) for t in expected["doubled"]]
        # split so the 43 documents that contain a doubling weigh as much as
        # the 257 that do not; otherwise `return []` scores 85.7%
        section = ("find_doubled_words: with a doubling" if want
                   else "find_doubled_words: without one")
        score.check(section, mine == want,
                    f"{doc_id}: got {mine}, expected {want}")
    except Exception as exc:
        score.check("find_doubled_words: with a doubling", False,
                    f"{doc_id}: raised {brief(exc)}")

    # --- tokenize: count, then the opening slice so a wrong split is visible
    try:
        tokens = part1.tokenize(body)
        score.check("tokenize: count", len(tokens) == expected["n_tokens"],
                    f"{doc_id}: got {len(tokens)} tokens, "
                    f"expected {expected['n_tokens']}")
        score.check("tokenize: sequence",
                    tokens[:25] == expected["first_tokens"],
                    f"{doc_id}: first tokens differ\n"
                    f"          got      {tokens[:12]}\n"
                    f"          expected {expected['first_tokens'][:12]}")
    except Exception as exc:
        score.check("tokenize: count", False, f"{doc_id}: raised {brief(exc)}")
        score.check("tokenize: sequence", False, f"{doc_id}: raised {brief(exc)}")

score.report("Part 1 — Reading the mail")
