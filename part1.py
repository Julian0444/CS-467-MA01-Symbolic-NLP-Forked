"""
CS 467 — MA01 Part 1: Reading the mail

Complete the three functions marked TODO. `split_message` is written for you.

Check your work with:   python3 grader1.py
"""

import re
import sys

if sys.version_info < (3, 8):
    sys.exit("Python 3.8 or later is required.")


# --------------------------------------------------------------------------
# PROVIDED — you do not need to change this
# --------------------------------------------------------------------------

def split_message(raw):
    """Return (header_block, body), split at the first blank line."""
    for separator in ("\n\n", "\r\n\r\n"):
        index = raw.find(separator)
        if index != -1:
            return raw[:index], raw[index + len(separator):]
    return raw, ""


# --------------------------------------------------------------------------
# TODO — your work starts here
# --------------------------------------------------------------------------

def parse_header(raw):
    """
    Read a message's header block and return five fields as a dict.

    Keys: message_id, date, sender, recipients, subject

        message_id   angle brackets stripped
        date         calendar date only, as YYYY-MM-DD
        sender       the email address, lowercased
        recipients   sorted list of lowercased addresses from the To: line
        subject      reply markers (Re:, Fw:, Fwd:) stripped from the front

    """
    # TODO: implement
    raise NotImplementedError


def find_doubled_words(text):
    """
    Find places where the same word was typed twice in a row.

    Return a list of (line_number, word) tuples. line_number is 0-based and
    refers to the line where the doubling STARTS.

    Use a backreference. Three exceptions:
      1. `had` and `that` never count
      2. a repeat does not count across a sentence boundary
      3. a repeat DOES count across a line break
    """
    # TODO: implement
    raise NotImplementedError


def tokenize(text):
    """
    Split text into a list of tokens.

    Contractions, hyphenated compounds, URLs, email addresses and numbers
    each stay whole. Punctuation becomes its own token.

    Watch your alternation order: `re` takes the first alternative that
    matches at a position, not the longest.
    """
    # TODO: implement
    raise NotImplementedError
