"""
CS 467 — MA01 Part 4: Assembling the engine

Complete the two functions marked TODO. See the assignment spec, Part 4.

Check your work with:   python3 grader4.py
"""

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from part1 import split_message, tokenize
from part3 import normalize, within_k

STRATEGIES = ("none", "stem", "lemma")


# --------------------------------------------------------------------------
# PROVIDED — you do not need to change these
# --------------------------------------------------------------------------

def load_corpus(corpus_dir):
    """Return {doc_id: body} for every message in corpus_dir."""
    corpus = {}
    for path in sorted(Path(corpus_dir).glob("*.txt")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        _, body = split_message(raw)
        corpus[path.stem] = body
    return corpus


def search(query, index, strategy, max_distance=0):
    """
    Rank documents by how many query words they match.

    Each query word is normalized the same way the index was built, then
    looked up. When max_distance > 0 the lookup also accepts index terms
    within that edit distance, so a misspelled query still finds documents.

    Returns [doc_id, ...] ranked by match count descending, then doc id.
    """
    hits = defaultdict(int)
    terms = list(index)

    for token in tokenize(query):
        if not token.isalpha():
            continue
        term = normalize(token, strategy)

        matched = set(index.get(term, ()))
        if max_distance > 0:
            for near in within_k(term, terms, max_distance):
                matched |= index[near]

        for doc_id in matched:
            hits[doc_id] += 1

    return [d for d, _ in sorted(hits.items(), key=lambda kv: (-kv[1], kv[0]))]


# --------------------------------------------------------------------------
# TODO — your work starts here
# --------------------------------------------------------------------------

def vocabulary_reduction(corpus_dir):
    """Return {"none": N, "stem": N, "lemma": N}: distinct terms per strategy."""
    # TODO: implement
    raise NotImplementedError


def build_index(corpus_dir, strategy):
    """Return an inverted index {normalized term: {doc_id, ...}}."""
    # TODO: implement
    raise NotImplementedError
