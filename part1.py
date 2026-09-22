"""
CS 467 — MA01 Part 1: Reading the mail

Complete the three functions marked TODO. See the assignment spec, Part 1.

Check your work with:   python3 grader1.py
"""

import re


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
    """Return {message_id, date, sender, recipients, subject} from a header block."""
    # TODO: implement
    raise NotImplementedError


def find_doubled_words(text):
    """Return [(line_number, word), ...] for each accidentally doubled word."""
    # TODO: implement
    raise NotImplementedError


def tokenize(text):
    """Return text split into a list of tokens."""
    # TODO: implement
    raise NotImplementedError
