"""
Shared grader plumbing. Not part of the assignment.

Every grader takes --data and --answers so the same file runs against the
public corpus now and a held-out corpus under CI later:

    python3 grader1.py                                  # public, what students run
    python3 grader1.py --data ../heldout --answers ../heldout_answers
"""

import argparse
import json
import re
import sys
from pathlib import Path


def parse_args(default_data="corpus", default_answers="answers"):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=default_data)
    ap.add_argument("--answers", default=default_answers)
    ap.add_argument("-v", "--verbose", action="store_true",
                    help="show every failure, not just the first few")
    return ap.parse_args()


def load_answers(answers_dir, name):
    path = Path(answers_dir) / name
    if not path.exists():
        sys.exit(f"answer key not found: {path}")
    return json.loads(path.read_text())


def brief(exc):
    """
    One readable line for an exception in a failure report.

    Some libraries raise very long messages -- nltk's LookupError is a
    twenty-line banner -- and printing repr() of one turns a grader report
    into a wall of escaped newlines. Keep the type, the first substantive
    line, and nothing else.
    """
    # nltk frames its messages in rows of asterisks; they carry nothing.
    text = re.sub(r"\*{3,}", " ", str(exc))
    text = " ".join(text.split())
    if len(text) > 160:
        text = text[:157] + "..."
    return f"{type(exc).__name__}: {text}" if text else type(exc).__name__


def require_python():
    if sys.version_info < (3, 8):
        sys.exit("Python 3.8 or later is required.")


class Score:
    """
    Scores by FUNCTION, not by check.

    Every function is worth the same amount. Within a function the checks
    average out, so a function that happens to generate 120 checks does not
    outweigh one that generates 3. Sections named "f: detail" are grouped
    under function "f".
    """

    def __init__(self, verbose=False, show=8):
        self.sections = {}
        self.order = []
        self.verbose = verbose
        self.show = show
        self.notes = []

    def check(self, section, ok, detail=""):
        if section not in self.sections:
            self.sections[section] = {"passed": 0, "total": 0, "fails": []}
            self.order.append(section)
        s = self.sections[section]
        s["total"] += 1
        if ok:
            s["passed"] += 1
        elif self.verbose or len(s["fails"]) < self.show:
            s["fails"].append(detail)

    def note(self, text):
        """Advisory only — printed in the report, never scored."""
        self.notes.append(text)

    def _function_of(self, section):
        return section.split(":", 1)[0].strip()

    def report(self, title):
        print(f"\n{'=' * 66}\n{title}\n{'=' * 66}")

        functions = []
        for section in self.order:
            fn = self._function_of(section)
            if fn not in functions:
                functions.append(fn)

        scores = {}
        for fn in functions:
            sections = [s for s in self.order if self._function_of(s) == fn]
            # each subsection contributes equally to its function
            parts = []
            for section in sections:
                s = self.sections[section]
                parts.append(s["passed"] / s["total"] if s["total"] else 0.0)
            scores[fn] = 100.0 * sum(parts) / len(parts) if parts else 0.0

            print(f"\n  {fn}   {scores[fn]:.1f}%")
            for section in sections:
                s = self.sections[section]
                pct = 100.0 * s["passed"] / s["total"] if s["total"] else 0.0
                label = section[len(fn):].lstrip(": ") or "overall"
                print(f"      {label:<28} {s['passed']:5d}/{s['total']:<5d} {pct:5.1f}%")
                for detail in s["fails"]:
                    print(f"          {detail}")
                hidden = s["total"] - s["passed"] - len(s["fails"])
                if hidden > 0 and not self.verbose:
                    print(f"          ... and {hidden} more (-v to see all)")

        for text in self.notes:
            print(f"\n  NOTE  {text}")

        total = sum(scores.values()) / len(scores) if scores else 0.0
        print(f"\n{'-' * 66}")
        print(f"  {len(scores)} functions, each worth "
              f"{100.0 / len(scores):.1f}%" if scores else "  no checks ran")
        print(f"  TOTAL {total:.1f}%")
        return total


def load_student(module_name, function_names):
    """Import the student's module and confirm the functions are implemented."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        module = __import__(module_name)
    except Exception as exc:
        sys.exit(f"could not import {module_name}.py: {exc}")

    missing = [f for f in function_names if not hasattr(module, f)]
    if missing:
        sys.exit(f"{module_name}.py is missing: {', '.join(missing)}")
    return module
