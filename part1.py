"""
CS 467 — MA01 Part 1: Reading the mail

Parse email headers, find doubled words and split text into tokens.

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
# IMPLEMENTATION — the patterns first, then the functions that use them
# --------------------------------------------------------------------------

# An email address. The mailbox name may contain dots, hyphens and
# apostrophes (a..martin@, o'neal.winfree@). The domain needs at least one dot.
_EMAIL = r"[\w.%+'-]+@[\w-]+(?:\.[\w-]+)+"
_ADDRESS = re.compile(_EMAIL, re.ASCII)

# Reply markers at the start of a subject: "Re:", "Fw:" or "Fwd:", repeated
# any number of times and in any capitalization.
_REPLY_PREFIX = re.compile(r"^(?:(?:re|fwd?)\s*:\s*)+", re.IGNORECASE)

# The date inside a Date: header: day, month abbreviation and year,
# as in "14 May 2001".
_DATE = re.compile(r"(\d{1,2})\s+([a-z]{3})\s+(\d{4})", re.IGNORECASE)
# Month abbreviations in calendar order, so position + 1 is the month number.
_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun",
           "jul", "aug", "sep", "oct", "nov", "dec"]

# A word, whitespace, then the same word again (\1 repeats group 1). Only
# whitespace may sit between the two, so a line break still counts as a
# doubling but a period, which ends a sentence, does not.
_DOUBLED = re.compile(r"\b([a-z]+)\s+\1\b", re.IGNORECASE | re.ASCII)

# The shapes a token can have. re takes the first alternative that matches,
# not the longest, so they are listed from most specific to least specific.
_TOKEN_SHAPES = [
    # Web link, with or without a scheme: http://intranet.enron.com/q3
    r"(?:https?://|www\.)[^\s<>]+",
    # Email address. It comes before the plain word so that
    # jane.doe@enron.com is not cut at the first dot.
    _EMAIL,
    # US phone number: optional 1, area code, three digits, four digits,
    # as in (713) 853-1411, 713.853.1411 or 1-800-735-1470.
    r"(?:1[ ./-])?(?:\(\d{3}\)|\d{3})[ ./-]\d{3}[ .-]\d{4}",
    # Number, with optional $, thousands commas, decimals and %: $140,000
    r"\$?\d+(?:,\d{3})*(?:\.\d+)?%?",
    # Word, with apostrophes or hyphens inside it: don't, year-end
    r"[a-z]+(?:['-][a-z]+)*",
    # Anything else: a single punctuation character.
    r"\S",
]
_TOKEN = re.compile("|".join(_TOKEN_SHAPES), re.IGNORECASE | re.ASCII)


def _iso_date(value):
    """Return a Date: header value as "YYYY-MM-DD", or "" if it has no date."""
    found = _DATE.search(value)
    if not found or found.group(2).lower() not in _MONTHS:
        return ""
    day, month, year = found.groups()
    month_number = _MONTHS.index(month.lower()) + 1
    return f"{year}-{month_number:02d}-{int(day):02d}"


def parse_header(raw):
    """Return {message_id, date, sender, recipients, subject} from a header block."""
    header, _ = split_message(raw)
    # A continuation line starts with a space or a tab. Replace its newline
    # and indent with one space so that every header sits on a single line.
    unfolded = re.sub(r"\r?\n[ \t]+", " ", header)

    # {lowercased header name: value}, e.g. {"subject": "RE: Q3 contract review"}
    fields = {}
    for line in unfolded.splitlines():
        name, colon, value = line.partition(":")
        if colon:
            fields[name.lower()] = value.strip()

    # A header that is absent stays None. One that is present but has
    # nothing left after cleaning becomes "".
    message_id = fields.get("message-id")
    if message_id is not None:
        message_id = message_id.strip("<>")

    date = fields.get("date")
    if date:
        date = _iso_date(date)

    sender = fields.get("from")
    if sender:
        address = _ADDRESS.search(sender)
        sender = address.group().lower() if address else ""

    # Always a list. The set drops an address that is listed twice.
    recipients = sorted(set(_ADDRESS.findall(fields.get("to", "").lower())))

    subject = fields.get("subject")
    if subject is not None:
        subject = _REPLY_PREFIX.sub("", subject)

    return {
        "message_id": message_id,
        "date": date,
        "sender": sender,
        "recipients": recipients,
        "subject": subject,
    }


def find_doubled_words(text):
    """Return [(line_number, word), ...] for each accidentally doubled word."""
    doubled = []
    for match in _DOUBLED.finditer(text):
        word = match.group(1)
        # "had had" and "that that" are grammatical English.
        if word.lower() not in ("had", "that"):
            # The 0-based line number is the count of newlines before the match.
            line_number = text.count("\n", 0, match.start())
            doubled.append((line_number, word))
    return doubled


def tokenize(text):
    """Return text split into a list of tokens."""
    return _TOKEN.findall(text)
