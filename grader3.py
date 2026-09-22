#!/usr/bin/env python3
"""
CS 467 — MA01 Part 3 autograder.

    python3 grader3.py          check your work
    python3 grader3.py -v       show every failure

resolve_identities is checked here against the worked example that ships with
the assignment. Your final grade uses a held-out set of addresses.
"""

import json
import random
import time
from pathlib import Path

from _common import (brief, Score, load_answers, load_student, parse_args,
                     require_python)

require_python()
args = parse_args(default_data="data/part3", default_answers="answers")
part3 = load_student("part3", ["edit_distance", "within_k", "normalize",
                               "resolve_identities"])
score = Score(verbose=args.verbose)

# --------------------------------------------------------------- edit_distance
CASES = [("kitten", "sitting", 3), ("contract", "contact", 1),
         ("same", "same", 0), ("", "abc", 3), ("abc", "", 3),
         ("intention", "execution", 5), ("flaw", "lawn", 2),
         ("a", "b", 1), ("", "", 0), ("sunday", "saturday", 3)]
for a, b, want in CASES:
    try:
        got = part3.edit_distance(a, b)
    except Exception as exc:
        score.check("edit_distance", False, f"({a!r},{b!r}) raised {brief(exc)}")
        continue
    score.check("edit_distance", got == want,
                f"({a!r},{b!r}): got {got}, expected {want}")

# symmetry and the triangle inequality catch subtly wrong tables
rng = random.Random(0)
letters = "abcdefgh"
for _ in range(40):
    a = "".join(rng.choice(letters) for _ in range(rng.randint(0, 7)))
    b = "".join(rng.choice(letters) for _ in range(rng.randint(0, 7)))
    try:
        d1, d2 = part3.edit_distance(a, b), part3.edit_distance(b, a)
        score.check("edit_distance: symmetry", d1 == d2,
                    f"({a!r},{b!r}): {d1} one way, {d2} the other")
    except Exception as exc:
        score.check("edit_distance: symmetry", False, f"raised {brief(exc)}")

# ------------------------------------------------------------------- within_k
# Expected results are precomputed in the answer key. Deriving them here would
# mean a naive scan of the whole word list per probe -- slower than the
# function being tested.
try:
    import nltk
    vocab = {w.lower() for w in nltk.corpus.words.words() if w.isalpha()}
    expected_k = load_answers(args.answers, "part3.json")
except Exception as exc:
    vocab = None
    # Do not pass silently: a section that cannot run is a section that
    # cannot be scored, and the grade must reflect that.
    hint = ("could not run: {} -- if this mentions missing nltk data, see the "
            "setup instructions in the assignment").format(type(exc).__name__)
    score.check("within_k: completeness", False, hint)
    score.check("within_k: efficiency", False, hint)

if vocab:
    t0 = time.time()
    results = {}
    for w in expected_k["within_k"]:
        try:
            results[w] = part3.within_k(w, vocab, 2)
        except Exception as exc:
            score.check("within_k: completeness", False, f"{w}: raised {brief(exc)}")
    elapsed = time.time() - t0

    for w, hits in results.items():
        want = expected_k["within_k"][w]
        score.check("within_k: completeness", list(hits) == want,
                    f"{w}: got {len(hits)} candidates {list(hits)[:4]}, "
                    f"expected {len(want)} {want[:4]}")

    # A naive scan takes minutes; the length prefilter takes seconds. The bar
    # is generous so a slow machine still passes a correct solution.
    budget = 150
    # an empty return is always fast, so timing only counts if the results
    # were right
    correct = all(list(results.get(w, [])) == expected_k["within_k"][w]
                  for w in expected_k["within_k"])
    score.check("within_k: efficiency", correct and elapsed < budget,
                f"{len(results)} lookups took {elapsed:.1f}s "
                f"(budget {budget}s)" if correct
                else "not timed: results were wrong")

# ------------------------------------------------------------------ normalize
NORM = [("Negotiated", "none", "n", "negotiated"),
        ("negotiated", "stem", "n", "negoti"),
        ("negotiating", "lemma", "v", "negotiate"),
        ("meetings", "lemma", "n", "meeting"),
        ("MEETINGS", "none", "n", "meetings"),
        ("running", "lemma", "v", "run")]
for word, strategy, pos, want in NORM:
    try:
        got = part3.normalize(word, strategy, pos)
    except Exception as exc:
        score.check("normalize", False, f"({word!r},{strategy!r}) raised {brief(exc)}")
        continue
    score.check("normalize", got == want,
                f"({word!r},{strategy!r}): got {got!r}, expected {want!r}")

# --------------------------------------------------------- resolve_identities
data = Path(args.data)
addr_f = data / "example_addresses.json"
name_f = data / "example_display_names.json"
key_f = data / "example_identities.json"

if addr_f.exists() and name_f.exists() and key_f.exists():
    addresses = json.loads(addr_f.read_text())
    names = json.loads(name_f.read_text())
    expected = json.loads(key_f.read_text())
    try:
        got = part3.resolve_identities(addresses, names)
    except Exception as exc:
        score.check("resolve_identities", False, f"raised {brief(exc)}")
        got = None

    if got is not None:
        # compare as sets of groups: the choice of dict key should not matter
        # beyond being the longest member, which we check separately
        want_groups = {tuple(sorted(v)) for v in expected.values()}
        got_groups = {tuple(sorted(v)) for v in got.values()}
        for group in sorted(want_groups):
            score.check("resolve_identities: grouping", group in got_groups,
                        f"missing group {list(group)}")
        for group in sorted(got_groups - want_groups):
            score.check("resolve_identities: grouping", False,
                        f"unexpected group {list(group)}")
        for canonical, members in got.items():
            score.check("resolve_identities: canonical key",
                        canonical == max(sorted(members), key=len),
                        f"key {canonical!r} is not the longest of {members}")
        covered = sorted(a for v in got.values() for a in v)
        score.check("resolve_identities: coverage", covered == sorted(addresses),
                    "every input address must appear in exactly one group")
else:
    score.check("resolve_identities", False,
                f"input files not found in {data}/ - expected "
                "example_addresses.json, example_display_names.json, "
                "example_identities.json")

score.report("Part 3 — Measuring sameness")
