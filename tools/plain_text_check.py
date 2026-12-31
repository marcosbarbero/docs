#!/usr/bin/env python3
"""Find wording that makes a page read as if an AI wrote it.

    plain_text_check.py PATH ...

Reads pages (.md, .html) and texts (.yml) in every language, without their
comments. The rules are the same as in the app's own repository: change both.
Exit 0 clean, 1 with one line for each finding. Stdlib only.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# Whole words, any case. Only phrases that have no plain use in our texts belong here.
PHRASES = [
    # English
    r"effortless(?:ly)?", r"seamlessly", r"elevate your", r"unleash", r"supercharge", r"game[- ]chang(?:er|ing)",
    r"cutting[- ]edge", r"delve", r"next level", r"look no further", r"say goodbye to", r"not just an?\b[^.]*\bbut",
    r"more than just", r"whether you['’]re", r"at your fingertips", r"unlock the (?:power|full potential)",
    # Portuguese
    r"sem esforço", r"próximo nível", r"diga adeus", r"muito mais do que", r"eleve (?:suas?|seus?)", r"na palma da sua mão",
    # Spanish
    r"sin esfuerzo", r"siguiente nivel", r"di adiós", r"mucho más que", r"eleva tus?", r"al alcance de tu mano",
    # German
    r"mühelos", r"nächste (?:level|stufe|ebene)", r"mehr als nur", r"verabschiede dich", r"entfessle", r"auf knopfdruck",
    # French
    r"sans effort", r"niveau supérieur", r"dites adieu", r"bien plus qu", r"sublimez", r"à portée de main",
    # Dutch
    r"moeiteloos", r"volgende niveau", r"zeg vaarwel", r"meer dan alleen", r"binnen handbereik", r"til je",
]

RULES = [
    ("em dash", re.compile("[\u2014\u2015]")),
    # German and Dutch set a pause with an en dash and spaces. A range such as 2–20 is fine everywhere.
    ("en dash used as a pause", re.compile(r"\s\u2013\s")),
    ("hidden character", re.compile("[\u200b\u2060\ufeff]")),
    ("emoji", re.compile("[\U0001f300-\U0001faff\u2728\u2705\u274c]")),
    ("stock phrase", re.compile(r"\b(?:" + "|".join(PHRASES) + r")\b", re.IGNORECASE)),
]
EN_DASH_LANGUAGES = ("de", "nl")


def findings(text: str, language: str = "") -> list[str]:
    found = []
    for name, pattern in RULES:
        if name.startswith("en dash") and language[:2] in EN_DASH_LANGUAGES:
            continue
        for match in pattern.finditer(text):
            around = text[max(0, match.start() - 25) : match.end() + 25]
            found.append(f"{name}: …{' '.join(around.split())}…")
    return found


def _language_of(path: Path) -> str:
    """The language in panoply/de/ or de.yml. Empty for English."""
    for part in (path.stem, *reversed(path.parts[:-1])):
        match = re.fullmatch(r"(de|nl|es|fr|pt)(?:-\w+)?", part, re.IGNORECASE)
        if match:
            return match[1].lower()
    return ""


def lines_of(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".html":
        # Comments go, and the line numbers stay right.
        blank = lambda match: "\n" * match[0].count("\n")
        text = re.sub(r"<!--.*?-->|{%-?\s*comment.*?endcomment\s*-?%}", blank, text, flags=re.DOTALL)
    lines = enumerate(text.splitlines(), 1)
    return [(n, line) for n, line in lines if not (path.suffix == ".yml" and line.lstrip().startswith("#"))]


def main() -> int:
    files: list[Path] = []
    for path in map(Path, sys.argv[1:]):
        if not path.exists():
            sys.exit(f"{path}: no such file")
        files += [path] if path.is_file() else sorted(f for f in path.rglob("*") if f.suffix in (".md", ".html", ".yml"))
    if not files:
        sys.exit("Which pages? Give at least one path.")
    problems = [
        f"{file}:{number}: {finding}"
        for file in files
        for number, line in lines_of(file)
        for finding in findings(line, _language_of(file))
    ]
    if problems:
        print("Some texts read as if an AI wrote them. Say it plainly instead:")
        print("  - " + "\n  - ".join(problems))
        return 1
    print(f"{len(files)} files are free of AI giveaways.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
