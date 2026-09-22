"""
CS 467 — MA01 Part 2: Relating word forms

Complete the function marked TODO.

Check your work with:   python3 grader2.py
"""

import json
import sys
from pathlib import Path

if sys.version_info < (3, 8):
    sys.exit("Python 3.8 or later is required.")

VOWELS = set("aeiou")

# Irregular verbs, provided. Check this first.
_HERE = Path(__file__).resolve().parent


def _data(name):
    """Find a data file whether data/ sits beside this file or one level up."""
    for p in (_HERE / "data" / name, _HERE.parent / "data" / name):
        if p.exists():
            return p
    raise SystemExit(f"{name} not found — expected in data/ beside part2.py "
                     "or in the repository root")


with open(_data("irregulars.json"), encoding="utf-8") as fh:
    IRREGULARS = json.load(fh)


def preterite(infinitive, stress):
    """
    Return the preterite (simple past) of an infinitive verb.

        preterite("submit", "final")     ->  "submitted"
        preterite("offer",  "nonfinal")  ->  "offered"

    infinitive: a lowercase verb
    stress:     "final" if the last syllable is stressed, else "nonfinal"

    """
    # TODO: implement
    raise NotImplementedError
