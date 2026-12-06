"""
CS 467 — MA01 Part 2: Relating word forms

Derive English preterites from the final letters and syllable stress.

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
# IMPLEMENTATION
# --------------------------------------------------------------------------

def preterite(infinitive, stress):
    """Return the preterite of infinitive. stress is "final" or "nonfinal"."""
    if infinitive in IRREGULARS:
        return IRREGULARS[infinitive]

    # Read the last three letters from right to left. Adding "ed" is the
    # default, and a state changes `out` only when the letters seen so far
    # ask for something else. Once the answer is known the state becomes
    # "done" and any letters left are ignored.
    state = "last_letter"
    out = infinitive + "ed"
    for letter in reversed(infinitive[-3:]):
        if state == "last_letter":
            if letter == "e":
                # file -> filed
                out = infinitive + "d"
                state = "done"
            elif letter in VOWELS or letter in "xw":
                # veto -> vetoed, fax -> faxed, review -> reviewed
                state = "done"
            elif letter == "y":
                state = "before_y"
            else:
                state = "before_consonant"
        elif state == "before_y":
            # consonant + y: copy -> copied. vowel + y: play -> played.
            if letter not in VOWELS:
                out = infinitive[:-1] + "ied"
            state = "done"
        elif state == "before_consonant":
            # Only a stressed vowel + consonant ending can double, so look
            # one letter further. Otherwise: watch -> watched, offer -> offered.
            if letter in VOWELS and stress == "final":
                state = "before_vowel_consonant"
            else:
                state = "done"
        elif state == "before_vowel_consonant":
            # consonant + vowel + consonant: submit -> submitted.
            # vowel + vowel + consonant: mail -> mailed.
            if letter not in VOWELS:
                out = infinitive + infinitive[-1] + "ed"
            state = "done"
    return out
