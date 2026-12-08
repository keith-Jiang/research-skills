import argparse
import re
import sys
from bisect import bisect_right
from collections import Counter
from pathlib import Path


WORD_BANS = [
    ("innovative", r"innovative"),
    ("pioneering", r"pioneering"),
    ("revolutionary", r"revolutionary"),
    ("transformative", r"transformative"),
    ("superior", r"superior"),
    ("surpass", r"surpass(?:es|ed|ing)?"),
    ("excel", r"excel(?:s|led|ling)?"),
    ("remarkable", r"remarkabl[ey]"),
    ("unprecedented", r"unprecedented"),
    ("breakthrough", r"breakthroughs?"),
    ("achieves SOTA", r"achiev(?:e|es|ed|ing)\s+(?:a\s+)?(?:new\s+)?SOTA"),
    ("general-purpose", r"general[- ]purpose"),
    ("is capable of", r"(?:is|are|was|were|be|been|being)\s+capable\s+of"),
    ("notably", r"notably"),
    ("yet (connective)", r"yet"),
    ("yielding", r"yielding"),
    ("at its essence", r"at\s+(?:its|their)\s+essence"),
    ("rather than", r"rather\s+than"),
    ("encompass", r"encompass(?:es|ed|ing)?"),
    ("differentiate", r"differentiat(?:e|es|ed|ing)"),
    ("reveal", r"reveal(?:s|ed|ing)?"),
    ("underscore", r"underscor(?:e|es|ed|ing)"),
    ("exhibit superior capability", r"exhibit(?:s|ed|ing)?\s+superior\s+capabilit(?:y|ies)"),
    ("exceed", r"exceed(?:s|ed|ing)?"),
    ("pave the way for", r"pav(?:e|es|ed|ing)\s+the\s+way"),
    ("highlight the potential of", r"highlight(?:s|ed|ing)?\s+the\s+potential"),
    ("profound challenges", r"profound\s+challenges?"),
    ("stems from", r"stem(?:s|med|ming)?\s+from"),
    ("held out", r"held[- ]?out"),
    ("rigid", r"rigid(?:ly)?"),
    ("impede", r"imped(?:e|es|ed|ing)"),
]
WORD_PATTERNS = [(label, re.compile(r"\b" + pattern + r"\b", re.I)) for label, pattern in WORD_BANS]

TEX_HINT = re.compile(r"\\(?:begin|section|subsection|cite[pt]?|ref|label|textbf|emph|documentclass)\b")
CITATION_LIST = re.compile(r"\(([^();]+(?:;[^();]+)+)\)")
AUTHOR_YEAR = re.compile(
    r"(?:(?:see(?:\s+also)?|e\.g\.|cf\.),?\s+)?"
    r"(?P<authors>.+?)(?:(?P<comma>[,，])[\s~]*|[\s~]+)"
    r"\d{4}[a-z]?(?:,[\s~]*\d{4}[a-z]?)*",
    re.I | re.S,
)
AUTHOR_LINK_WORDS = {
    "al", "and", "d", "da", "de", "del", "den", "der", "di", "du", "et",
    "for", "l", "la", "le", "of", "the", "van", "von",
}
RIGID_TERM_BEFORE = re.compile(r"(?:non|semi)-$", re.I)
RIGID_TERM_AFTER = re.compile(r"[- ](?:body|bodies|transformations?|registration|motion|alignment)\b", re.I)


def blank(text, spans):
    chars = list(text)
    for start, end in spans:
        for i in range(start, end):
            if chars[i] != "\n":
                chars[i] = " "
    return "".join(chars)


def mask(text, pattern, flags=0):
    return blank(text, [m.span() for m in re.finditer(pattern, text, flags)])


def mask_math(text):
    text = mask(text, r"\$\$.*?\$\$", re.S)
    text = mask(text, r"\\\[.*?\\\]", re.S)
    return mask(text, r"\\\(.*?\\\)", re.S)


def mask_tex(text):
    text = mask(text, r"\\begin\{(verbatim|Verbatim|lstlisting|minted|comment)\*?\}.*?\\end\{\1\*?\}", re.S)
    text = mask(text, r"\\verb\*?([^\sA-Za-z*])(?:(?!\1).)*\1")
    text = mask(text, r"\\(?:url|href|includegraphics|input|include|bibliography(?:style)?)\*?(?:\[[^\]]*\])?\{[^}]*\}")
    text = mask(text, r"(?<!\\)%[^\n]*")
    text = mask_math(text)
    text = mask(text, r"(?<!\\)\$(?:\\.|[^$\\\n]|\n(?![ \t]*\n))+?\$")
    text = mask(text, r"\\begin\{(equation|align|alignat|flalign|gather|multline|eqnarray|displaymath|math)\*?\}.*?\\end\{\1\*?\}", re.S)
    text = mask(text, r"\\begin\{(tabular|tabularx|tabulary|longtable|array|tabu)\*?\}.*?\\end\{\1\*?\}", re.S)
    return mask(text, r"\\(?:[A-Za-z]*(?:cite|ref)[A-Za-z]*|label)\*?(?:\[[^\]]*\])*\{[^}]*\}")


def mask_md(text):
    text = mask(text, r"\A---[ \t]*\n.*?\n---[ \t]*\n", re.S)
    text = mask(text, r"^[ \t]*(```|~~~).*?^[ \t]*\1", re.S | re.M)
    text = mask(text, r"`[^`\n]+`")
    text = mask(text, r"<!--.*?-->", re.S)
    text = mask_math(text)
    text = mask(text, r"(?<![\\$\w])\$(?=\S)(?:\\.|[^$\\\n])+?(?<=\S)\$(?!\w)")
    text = mask(text, r"^[ \t]*\|.*\|[ \t]*$", re.M)
    text = mask(text, r"\]\([^)\s]*\)")
    return mask(text, r"&#?\w+;")


def looks_like_author_year(entry):
    match = AUTHOR_YEAR.fullmatch(entry.strip())
    if not match:
        return False
    words = re.split(r"[\s~.,&\\'’‐‑-]+", match["authors"])
    names = [word for word in words if word and word not in AUTHOR_LINK_WORDS]
    if not names or any(not word.isalpha() or word[0].islower() for word in names):
        return False
    # Without capital letters, use the comma before the year to distinguish names from prose.
    return bool(match["comma"]) or any(word[0].isupper() for word in names)


def mask_common(text):
    text = mask(text, r"https?://\S+")
    citations = (
        match.span()
        for match in CITATION_LIST.finditer(text)
        if all(looks_like_author_year(entry) for entry in match[1].split(";"))
    )
    return blank(text, citations)


def yet_is_exempt(text, start, end):
    before = text[max(0, start - 60):start]
    after = text[end:end + 20]
    if re.search(r"\b(?:not|as|nor)\s+$", before, re.I):
        return True  # not yet, as yet
    if re.match(r"\s+(?:to|another|again|more)\b", after, re.I):
        return True  # yet to be tested, yet another
    if re.match(r"\s*(?:[.,;:!?)]|$)", after):
        clause = re.split(r"[.;:!?]", before)[-1]
        return bool(re.search(r"\b(?:not|never|no)\b|n't\b", clause, re.I))  # have not tested it yet.
    return False


def rigid_is_exempt(text, start, end):
    return bool(RIGID_TERM_BEFORE.search(text[max(0, start - 5):start]) or RIGID_TERM_AFTER.match(text, end))


EXEMPTIONS = {"yet (connective)": yet_is_exempt, "rigid": rigid_is_exempt}


def line_of(text, index):
    start = text.rfind("\n", 0, index) + 1
    end = text.find("\n", index)
    return text[start:len(text) if end == -1 else end]


def find_hits(text):
    hits = [(m.start(), m.end(), "em-dash") for m in re.finditer("\u2014+", text)]
    hits += [(m.start(), m.end(), "em-dash") for m in re.finditer("(?<=\\s)\u2013(?=\\s)", text)]
    for m in re.finditer(r"-{2,}", text):
        if line_of(text, m.start()).strip() == m.group():
            continue  # horizontal rule or front-matter fence
        spaced = text[m.start() - 1:m.start()].isspace() and text[m.end():m.end() + 1].isspace()
        if len(m.group()) == 2 and not spaced:
            continue  # "10--12" is a range
        hits.append((m.start(), m.end(), "em-dash"))
    hits += [(m.start(), m.end(), "semicolon") for m in re.finditer(r"(?<!\\);", text)]
    for label, pattern in WORD_PATTERNS:
        exempt = EXEMPTIONS.get(label)
        for m in pattern.finditer(text):
            if exempt and exempt(text, m.start(), m.end()):
                continue
            hits.append((m.start(), m.end(), label))
    kept, max_end = [], -1
    for start, end, label in sorted(hits, key=lambda hit: (hit[0], -hit[1])):
        if end <= max_end:
            continue  # nested in a longer hit, e.g. "superior" in "exhibit superior capability"
        kept.append((start, end, label))
        max_end = end
    return kept


def report(name, text, hits):
    line_starts = [0] + [i + 1 for i, ch in enumerate(text) if ch == "\n"]
    for start, end, label in hits:
        row = bisect_right(line_starts, start) - 1
        line_start = line_starts[row]
        line_end = text.find("\n", start)
        line_end = len(text) if line_end == -1 else line_end
        left_start = max(line_start, start - 40)
        right_end = min(line_end, end + 40)
        left = ("..." if left_start > line_start else "") + text[left_start:start]
        right = text[end:right_end] + ("..." if right_end < line_end else "")
        print(f"{name}:{row + 1}:{start - line_start + 1}: {label}: {left}[{text[start:end]}]{right}")


def detect_format(path, text, requested):
    if requested != "auto":
        return requested
    suffix = path.suffix.lower() if path else ""
    if suffix == ".tex":
        return "tex"
    if suffix in (".md", ".markdown"):
        return "md"
    return "tex" if TEX_HINT.search(text) else "md"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Report em-dashes, semicolons, and banned AI-tone words in paper prose."
    )
    parser.add_argument("paths", nargs="*", help='files to scan; "-" or no path reads stdin')
    parser.add_argument(
        "--format", choices=("auto", "tex", "md"), default="auto",
        help="markup to skip; auto decides by file suffix, then by content",
    )
    args = parser.parse_args(argv)

    counts = Counter()
    for raw in args.paths or ["-"]:
        path = None if raw == "-" else Path(raw)
        try:
            text = sys.stdin.read() if path is None else path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            print(f"check_hard_bans: {exc}", file=sys.stderr)
            return 2
        text = text.replace("\r\n", "\n")
        fmt = detect_format(path, text, args.format)
        hits = find_hits(mask_common(mask_tex(text) if fmt == "tex" else mask_md(text)))
        report("<stdin>" if path is None else raw, text, hits)
        counts.update(label for _, _, label in hits)

    total = sum(counts.values())
    if not total:
        print("No hard-ban hits.")
        return 0
    print(f"\n{total} hit(s):")
    for label, count in counts.most_common():
        print(f"  {label}: {count}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
