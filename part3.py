"""
CS 467 — MA01 Part 3: Measuring sameness

Complete the four functions marked TODO. See the assignment spec, Part 3.

Check your work with:   python3 grader3.py
"""

from nltk.stem import PorterStemmer, WordNetLemmatizer


# --------------------------------------------------------------------------
# PROVIDED — use these in normalize
# --------------------------------------------------------------------------

_STEMMER = PorterStemmer()          # _STEMMER.stem(word)
_LEMMATIZER = WordNetLemmatizer()   # _LEMMATIZER.lemmatize(word, pos)


# --------------------------------------------------------------------------
# TODO — your work starts here
# --------------------------------------------------------------------------

def edit_distance(src, tgt):
    """Return the Levenshtein distance between src and tgt."""
    # TODO: implement
    raise NotImplementedError


def within_k(word, candidates, k):
    """Return the candidates within edit distance k of word, closest first."""
    # TODO: implement
    raise NotImplementedError


def normalize(word, strategy, pos="n"):
    """Return word reduced by strategy: "none", "stem" or "lemma"."""
    # TODO: implement
    raise NotImplementedError


def resolve_identities(addresses, display_names):
    """Return {longest_address: sorted list of addresses}, one entry per person."""
    # TODO: implement
    raise NotImplementedError
