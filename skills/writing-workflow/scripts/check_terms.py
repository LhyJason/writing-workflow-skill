"""Find banned synonyms from a glossary in draft files.

Usage:
    python check_terms.py <glossary.md> <draft> [<draft> ...]

The glossary is a Markdown table with a "Term" column and a "Banned synonyms"
column (several synonyms separated by ';'), as in assets/glossary.md.
Exit code: 0 = nothing found, 1 = banned synonyms found, 2 = usage or glossary error.
"""

import re
import sys


def split_row(line):
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def is_separator(cells):
    return all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c) and any(cells)


def read_glossary(path):
    """Return a list of (banned synonym, preferred term)."""
    with open(path, encoding="utf-8-sig") as f:
        rows = [split_row(ln) for ln in f if ln.lstrip().startswith("|")]
    if not rows:
        raise ValueError("no Markdown table found in the glossary")

    header = [c.lower() for c in rows[0]]
    term_col = next((i for i, c in enumerate(header) if c in ("term", "术语")), None)
    banned_col = next(
        (i for i, c in enumerate(header) if "banned" in c or "禁用" in c), None
    )
    if term_col is None or banned_col is None:
        raise ValueError('the table needs a "Term" column and a "Banned synonyms" column')

    pairs = []
    for cells in rows[1:]:
        if is_separator(cells) or len(cells) <= max(term_col, banned_col):
            continue
        term = cells[term_col]
        if [c.lower() for c in cells] == header:
            continue  # header row of a further table in the same file
        for synonym in re.split(r"[;；]", cells[banned_col]):
            synonym = synonym.strip()
            if term and synonym:
                pairs.append((synonym, term))
    return pairs


def make_pattern(synonym):
    """Match the synonym as a whole word; spaces also match hyphens and repeated spaces."""
    parts = [re.escape(p) for p in re.split(r"[\s\-]+", synonym) if p]
    body = r"[\s\-]+".join(parts)
    # Word boundaries only on sides that are ASCII letters or digits, so CJK terms still match.
    left = r"(?<![A-Za-z0-9])" if re.match(r"[A-Za-z0-9]", synonym) else ""
    right = r"(?![A-Za-z0-9])" if re.search(r"[A-Za-z0-9]$", synonym) else ""
    return re.compile(left + body + right, re.IGNORECASE)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

    try:
        pairs = read_glossary(argv[1])
    except (OSError, ValueError) as err:
        print(f"Glossary error: {err}")
        return 2
    if not pairs:
        print("The glossary lists no banned synonyms; nothing to check.")
        return 0

    patterns = [(make_pattern(s), s, t) for s, t in pairs]
    hits = 0
    for draft in argv[2:]:
        try:
            with open(draft, encoding="utf-8-sig") as f:
                lines = f.readlines()
        except OSError as err:
            print(f"Cannot read {draft}: {err}")
            return 2
        for number, line in enumerate(lines, start=1):
            for pattern, synonym, term in patterns:
                for match in pattern.finditer(line):
                    hits += 1
                    print(f'{draft}:{number}: "{match.group(0)}" -> use "{term}"')

    if hits:
        print(f"\n{hits} banned synonym(s) found.")
        return 1
    print(f"No banned synonyms found ({len(pairs)} checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
