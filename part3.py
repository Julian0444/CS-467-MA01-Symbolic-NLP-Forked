"""
CS 467 — MA01 Part 3: Measuring sameness

Complete the four functions marked TODO.

edit_distance must be written from scratch.

Check your work with:   python3 grader3.py
"""

import sys
from pathlib import Path

if sys.version_info < (3, 8):
    sys.exit("Python 3.8 or later is required.")

import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

_STEMMER = PorterStemmer()
_LEMMATIZER = WordNetLemmatizer()


def edit_distance(src, tgt):
    """
    Return the Levenshtein distance between two strings: the fewest
    single-character insertions, deletions and substitutions that turn
    src into tgt.

    """
    # TODO: implement
    raise NotImplementedError


def within_k(word, candidates, k):
    """
    Return every candidate within edit distance k of word, sorted by
    distance and then alphabetically.

    """
    # TODO: implement
    raise NotImplementedError


def normalize(word, strategy, pos="n"):
    """
    Reduce a word to a form that related words also reduce to.

    strategy: "none"  lowercase only
              "stem"  Porter stemmer      (_STEMMER.stem)
              "lemma" WordNet lemmatizer  (_LEMMATIZER.lemmatize)
    pos:      "n" noun, "v" verb, "a" adjective. Only "lemma" uses it.
    """
    # TODO: implement
    raise NotImplementedError


def resolve_identities(addresses, display_names):
    """
    Group email addresses by the person they belong to.

    addresses:     list of addresses to group
    display_names: {address: name from the X-From header}. Some addresses
                   are missing from this dict.

    Return {longest_address_in_group: sorted list of that group's addresses}.
    Every input address lands in exactly one group, including people who
    only have one.

    """
    # TODO: implement
    raise NotImplementedError
