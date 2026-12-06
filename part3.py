"""
CS 467 — MA01 Part 3: Measuring sameness

Edit distance, fuzzy lookup, word normalization and identity resolution.

Check your work with:   python3 grader3.py
"""

import re

from nltk.stem import PorterStemmer, WordNetLemmatizer


# --------------------------------------------------------------------------
# PROVIDED — use these in normalize
# --------------------------------------------------------------------------

_STEMMER = PorterStemmer()          # _STEMMER.stem(word)
_LEMMATIZER = WordNetLemmatizer()   # _LEMMATIZER.lemmatize(word, pos)


# --------------------------------------------------------------------------
# IMPLEMENTATION
# --------------------------------------------------------------------------

def edit_distance(src, tgt):
    """Return the Levenshtein distance between src and tgt."""
    # Dynamic programming table. The cell at (row, column) is the distance
    # between the first `row` letters of src and the first `column` letters
    # of tgt. A cell only looks at the row above it, so two rows are kept
    # instead of the whole table.
    previous = list(range(len(tgt) + 1))    # row 0: insert every letter of tgt
    for row, src_char in enumerate(src, start=1):
        current = [row]                     # column 0: delete every letter so far
        for column, tgt_char in enumerate(tgt, start=1):
            current.append(min(
                previous[column] + 1,                           # delete
                current[column - 1] + 1,                        # insert
                previous[column - 1] + (src_char != tgt_char),  # substitute or match
            ))
        previous = current
    return previous[-1]


def within_k(word, candidates, k):
    """Return the candidates within edit distance k of word, closest first."""
    hits = []
    for candidate in candidates:
        # Two strings whose lengths differ by more than k cannot be within
        # k edits. Checking that first avoids filling a table for them.
        if abs(len(candidate) - len(word)) > k:
            continue
        distance = edit_distance(word, candidate)
        if distance <= k:
            hits.append((distance, candidate))
    # Tuples sort by distance first and then alphabetically.
    return [candidate for _, candidate in sorted(hits)]


def normalize(word, strategy, pos="n"):
    """Return word reduced by strategy: "none", "stem" or "lemma"."""
    word = word.lower()
    if strategy == "none":
        return word
    if strategy == "stem":
        return _STEMMER.stem(word)
    if strategy == "lemma":
        return _LEMMATIZER.lemmatize(word, pos)
    raise ValueError(f"Unknown normalization strategy: {strategy!r}")


def resolve_identities(addresses, display_names):
    """Return {longest_address: sorted list of addresses}, one entry per person."""
    groups = {}         # {reduced name: [addresses]}
    identities = {}
    for address in sorted(set(addresses)):
        name = display_names.get(address, "").lower()
        # Runs of two or more letters. This keeps "la" and "rose" and drops
        # middle initials, commas and periods.
        parts = re.findall(r"[a-z]{2,}", name)
        if parts:
            # Sorting makes "Martin, Thomas" and "Thomas Martin" the same key.
            key = tuple(sorted(parts))
            groups.setdefault(key, []).append(address)
        else:
            # No usable name, so nothing links this address to another one.
            identities[address] = [address]

    for members in groups.values():
        # Members arrive alphabetically, which also breaks ties in length.
        identities[max(members, key=len)] = members
    return identities
