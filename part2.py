"""
CS 467 — MA01 Part 2: Relating word forms

Complete the function marked TODO. See the assignment spec, Part 2.

Check your work with:   python3 grader2.py
"""

import json
from pathlib import Path


# --------------------------------------------------------------------------
# PROVIDED — you do not need to change these
# --------------------------------------------------------------------------

VOWELS = set("aeiou")

# Irregular verbs: {infinitive: preterite}. Check this before applying rules.
_DATA = Path(__file__).resolve().parent / "data" / "part2" / "irregulars.json"
with open(_DATA, encoding="utf-8") as fh:
    IRREGULARS = json.load(fh)


# --------------------------------------------------------------------------
# TODO — your work starts here
# --------------------------------------------------------------------------

def preterite(infinitive, stress):
    """Return the preterite of infinitive. stress is "final" or "nonfinal"."""
    # TODO: implement
    raise NotImplementedError
