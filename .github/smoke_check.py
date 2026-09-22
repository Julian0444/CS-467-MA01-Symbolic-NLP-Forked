#!/usr/bin/env python3
"""
Smoke check. Confirms the four submitted files import and that every graded
function can be called the way the autograders and part4.py call it.

This says nothing about whether the answers are correct. It exists so that
"my submission doesn't even load" is caught before the due date rather than
during grading.
"""

import importlib
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# module -> {function: (documented signature, argument counts it is called with)}
# Every call site passes arguments positionally, so parameter NAMES are the
# student's own business; only the number of arguments has to work. normalize
# is called with 3 by grader3 and with 2 by part4.py, which relies on the
# default for pos.
EXPECTED = {
    "part1": {
        "split_message": ("split_message(raw)", [1]),
        "parse_header": ("parse_header(raw)", [1]),
        "find_doubled_words": ("find_doubled_words(text)", [1]),
        "tokenize": ("tokenize(text)", [1]),
    },
    "part2": {
        "preterite": ("preterite(infinitive, stress)", [2]),
    },
    "part3": {
        "edit_distance": ("edit_distance(src, tgt)", [2]),
        "within_k": ("within_k(word, candidates, k)", [3]),
        "normalize": ("normalize(word, strategy, pos='n')", [2, 3]),
        "resolve_identities": ("resolve_identities(addresses, display_names)", [2]),
    },
    "part4": {
        "load_corpus": ("load_corpus(corpus_dir)", [1]),
        "vocabulary_reduction": ("vocabulary_reduction(corpus_dir)", [1]),
        "build_index": ("build_index(corpus_dir, strategy)", [2]),
        "search": ("search(query, index, strategy, max_distance=0)", [4]),
    },
}

problems = []

for module_name, functions in EXPECTED.items():
    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        problems.append(f"{module_name}.py does not import: "
                        f"{type(exc).__name__}: {exc}")
        continue

    for name, (documented, arg_counts) in functions.items():
        fn = getattr(module, name, None)
        if fn is None:
            problems.append(f"{module_name}.py is missing {name}()")
            continue
        if not callable(fn):
            problems.append(f"{module_name}.{name} is not a function")
            continue
        try:
            sig = inspect.signature(fn)
        except (TypeError, ValueError):
            continue  # builtins and C functions have no inspectable signature
        for n in arg_counts:
            try:
                sig.bind(*([None] * n))
            except TypeError:
                problems.append(
                    f"{module_name}.{name}{sig} cannot be called with {n} "
                    f"argument(s) -- it is called that way. Expected "
                    f"{documented}")
                break

print("=" * 66)
print("Smoke check — does this submission load?")
print("=" * 66)

if problems:
    for p in problems:
        print(f"  FAIL  {p}")
    print(f"\n{len(problems)} problem(s). Fix these before submitting.")
    sys.exit(1)

print("  OK — all four files import and every graded function can be")
print("       called the way the autograders call it.")
print("\n  This does NOT mean your answers are correct. Run the autograders:")
print("       python3 grader1.py   (and 2, 3, 4)")
