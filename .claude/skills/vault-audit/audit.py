#!/usr/bin/env python3
"""Strict, read-only audit of vault notes against the templates and CLAUDE.md.

Scope: permanent notes (01-finance, 02-business, 03-relationships, 04-ai-applied,
08-mental-models), decision records (05-decisions) and literature notes (07-resources).
Links are resolved against the whole vault. Stdlib only.

Usage (from the vault root):
    python .claude/skills/vault-audit/audit.py [all | <folder> | <note.md>]

Exit code 1 if any FAIL is found, 0 otherwise.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

VAULT = Path(__file__).resolve().parents[3]

PERMANENT_ROOTS = ["01-finance", "02-business", "03-relationships", "04-ai-applied", "08-mental-models"]
DECISION_ROOT = "05-decisions"
LITERATURE_ROOT = "07-resources"
SKIP_FILES = {"study-roadmap.md"}
SKIP_DIRS = {".git", ".obsidian", ".claude", "node_modules"}

# Empty set means the notes sit directly in the root folder, with no subfolder.
SUBFOLDERS = {
    "01-finance": {"personal-finance", "corporate-finance"},
    "02-business": set(),
    "03-relationships": {"professional", "personal"},
    "04-ai-applied": set(),
    "08-mental-models": set(),
}
PERMANENT_DOMAINS = {"personal-finance", "corporate-finance", "business", "professional-relationships",
                     "personal-relationships", "ai-applied", "mental-model"}
DECISION_DOMAINS = {"corporate-finance", "personal-finance", "business", "professional-relationships",
                    "personal-relationships", "ai-applied"}
LITERATURE_DOMAINS = PERMANENT_DOMAINS
LITERATURE_TYPES = {"book", "article", "report", "course", "paper", "video", "chapter"}
STATUS_VALUES = {"seed", "growing", "evergreen"}
DECISION_STATUS = {"open", "reviewed"}
REVERSIBILITY = {"one-way", "two-way"}

PERMANENT_KEYS = {"tags", "related", "domain", "sources"}
LITERATURE_KEYS = {"tags", "type", "domain", "sources", "author", "date_read"}
CHAPTER_KEYS = LITERATURE_KEYS | {"book", "part", "chapter"}
CHAPTER_SECTIONS = ["Summary", "Key Ideas", "Rule", "Evidence Check", "Question to Test", "Links"]
DECISION_KEYS = {"tags", "domain", "decided", "review_by", "reversibility"}
PERMANENT_SECTIONS = ["Intuition", "Mechanics", "In Practice", "Exercises"]
DECISION_SECTIONS = ["Question", "Options", "Criteria", "Assumptions", "Decision", "What Would Change My Mind"]
IN_PRACTICE_LABELS = {"Corporate", "Personal", "Professional", "AI"}
EXERCISE_LABELS = ["Basic", "Intermediate", "Advanced"]
DAILY_SECTION = "Daily Practice"
MIN_DAILY_DRILLS = 3
DAILY_DRILL = re.compile(r"^- \*\*[^*]+\*\* — .+Track: .+")
TLDR_PREFIX = "> **TL;DR** — "
TABLE_HEADER = "| Element | Definition / formula | Why it matters |"
DECISION_TABLE_HEADER = "| Option | Upside | Downside | Cost / numbers |"

MAX_NOTE_LINES = 70
MAX_CODE_LINES = 20

WIKILINK = re.compile(r"\[\[([^\]]*)\]\]")
FILENAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SENTENCE_END = re.compile(r"[.!?](?=\s|$)")
PLAIN_SEE = re.compile(r"\bsee [A-Z]")
BOLD_LABEL = re.compile(r"^\*\*[^*]+\*\*")

# Leftovers from templates/*.md. Any match is a FAIL.
PLACEHOLDERS = [
    (re.compile(r"\[\[\s*\]\]"), "empty wikilink [[]]"),
    (re.compile(r'""'), 'empty quoted value ""'),
    (re.compile(r"<domain>|<personal-finance \||YYYY-MM-DD|status/open \| status/reviewed"),
     "template placeholder left in frontmatter"),
    (re.compile(r"One sentence\. The one thing|Plain language\. Analogy first|The framework, formula, or model\. Show"
                r"|Ch / Section|Personal reaction in terms of ideas|2-4 sentences: what this resource"
                r"|The decision in one sentence|Each assumption that the choice depends on"
                r"|Specific signals that would make me reverse"),
     "template guidance text left in note"),
    (re.compile(r"\| \.\.\. \|"), "template table placeholder"),
    (re.compile(r"<!--"), "HTML comment left from template"),
    (re.compile(r"note-slug|\[\[note\]\]|\[\[\]\]|what it covers in one line|what is missing and why it matters"),
     "template link or text placeholder"),
    (re.compile(r'^> "\.\.\."'), "template quote placeholder"),
    (re.compile(r"^\d+\.\s*$"), "empty numbered item"),
    (re.compile(r"(?::|—)\s*\.\.\.\s*$"), "unfilled '...' placeholder at end of line"),
]


class Note:
    def __init__(self, path: Path, kind: str) -> None:
        self.path = path
        self.kind = kind  # "permanent", "decision" or "literature"
        self.rel = path.relative_to(VAULT).as_posix()
        self.lines = path.read_text(encoding="utf-8").splitlines()
        self.fm = parse_frontmatter(self.lines)
        self.mask = fence_mask(self.lines)
        self.secs = sections(self.lines, self.mask)


class Report:
    def __init__(self) -> None:
        self.by_note: dict[str, list[tuple[str, int, str, str]]] = defaultdict(list)

    def add(self, note: Note, sev: str, line: int, rule: str, msg: str) -> None:
        self.by_note[note.rel].append((sev, line, rule, msg))


def unquote(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        s = s[1:-1]
    return s


def parse_frontmatter(lines: list[str]) -> dict | None:
    """Minimal YAML reader: top-level scalars and '  - item' lists. Returns None if absent."""
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = lines.index("---", 1)  # 0-based index of closing fence
    except ValueError:
        return None
    fm: dict = {}
    key = None
    for n in range(2, end + 1):  # 1-based line numbers inside the block
        raw = lines[n - 1]
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", raw)
        if m:
            key = m.group(1)
            fm[key] = {"value": unquote(m.group(2)), "line": n, "items": []}
        elif raw.startswith("  - ") and key is not None:
            fm[key]["items"].append((unquote(raw[4:]), n))
    return fm


def fence_mask(lines: list[str]) -> set[int]:
    """1-based line numbers that sit inside fenced code blocks (fence lines included)."""
    inside: set[int] = set()
    open_at = None
    for n, t in enumerate(lines, 1):
        if open_at is None:
            if t.strip().startswith("```"):
                open_at = n
                inside.add(n)
        else:
            inside.add(n)
            if t.strip() == "```":
                open_at = None
    return inside


def sections(lines: list[str], mask: set[int]) -> list[tuple[str, int, list[tuple[int, str]]]]:
    """H2 sections as (title, heading_line, [(line_no, text), ...]) ignoring code fences."""
    out: list[tuple[str, int, list[tuple[int, str]]]] = []
    for n, t in enumerate(lines, 1):
        if n in mask:
            if out:
                out[-1][2].append((n, t))
            continue
        if t.startswith("## "):
            out.append((t[3:].strip(), n, []))
        elif out:
            out[-1][2].append((n, t))
    return out


def code_blocks(lines: list[str]) -> list[tuple[int, int, str]]:
    """(start_line, body_length, language) for each fenced block."""
    blocks = []
    start = None
    lang = ""
    for n, t in enumerate(lines, 1):
        s = t.strip()
        if start is None:
            if s.startswith("```"):
                start, lang = n, s[3:].strip()
        elif s == "```":
            blocks.append((start, n - start - 1, lang))
            start = None
    return blocks


def scalar(note: Note, key: str) -> str:
    f = note.fm.get(key) if note.fm else None
    return f["value"] if f else ""


def items(note: Note, key: str) -> list[tuple[str, int]]:
    f = note.fm.get(key) if note.fm else None
    return f["items"] if f else []


def section(note: Note, title: str):
    for s in note.secs:
        if s[0] == title:
            return s
    return None


def sentence_count(text: str) -> int:
    return len(SENTENCE_END.findall(text))


def check_common(note: Note, rep: Report) -> None:
    for n, t in enumerate(note.lines, 1):
        for pat, msg in PLACEHOLDERS:
            if pat.search(t):
                rep.add(note, "FAIL", n, "placeholder", msg)
        if n not in note.mask:
            if t.startswith("# "):
                rep.add(note, "FAIL", n, "h1", "no H1: the filename is the title")
            if "Forward link" in t:
                rep.add(note, "FAIL", n, "forward-link", "'Forward link' is banned; use a [[wikilink]] in context")
            if PLAIN_SEE.search(t):
                rep.add(note, "WARN", n, "plain-see", "plain-text 'see X' reference; use a [[wikilink]]")
    if not FILENAME.match(note.path.stem):
        rep.add(note, "FAIL", 1, "filename", "filename must be lowercase kebab-case")
    if note.fm is None:
        rep.add(note, "FAIL", 1, "frontmatter", "missing YAML frontmatter block")


def check_status_and_domain(note: Note, rep: Report, domains: set[str]) -> None:
    status = [v[len("status/"):] for v, _ in items(note, "tags") if v.startswith("status/")]
    if len(status) != 1 or status[0] not in STATUS_VALUES:
        rep.add(note, "FAIL", note.fm["tags"]["line"], "tags",
                f"exactly one status/<seed|growing|evergreen> tag required; found {status}")
    domain = scalar(note, "domain")
    if domain not in domains:
        rep.add(note, "FAIL", note.fm["domain"]["line"], "domain", f"domain '{domain}' not in allowed list")


def check_permanent(note: Note, rep: Report) -> None:
    fm = note.fm
    for key in sorted(PERMANENT_KEYS - fm.keys()):
        rep.add(note, "FAIL", 1, "frontmatter", f"missing key '{key}'")
    for key in sorted(fm.keys() - PERMANENT_KEYS):
        rep.add(note, "FAIL", fm[key]["line"], "frontmatter", f"unexpected key '{key}'")
    if PERMANENT_KEYS - fm.keys():
        return

    tag_values = {v for v, _ in items(note, "tags")}
    check_status_and_domain(note, rep, PERMANENT_DOMAINS)
    domain = scalar(note, "domain")
    if domain and domain not in tag_values:
        rep.add(note, "FAIL", note.fm["tags"]["line"], "tags", f"tags must include the domain tag '{domain}'")

    valid_related = 0
    for v, n in items(note, "related"):
        if WIKILINK.fullmatch(v):
            valid_related += 1
        else:
            rep.add(note, "FAIL", n, "related", "related entries must be [[wikilinks]]")
    if valid_related < 2:
        rep.add(note, "FAIL", fm["related"]["line"], "related", f"needs at least 2 related links; found {valid_related}")

    sources = [(v, n) for v, n in items(note, "sources") if v]
    if not sources:
        rep.add(note, "FAIL", fm["sources"]["line"], "sources", "sources is empty; cite a URL or a literature note")
    for v, n in sources:
        if not (v.startswith(("http://", "https://")) or WIKILINK.search(v)):
            rep.add(note, "WARN", n, "sources", f"source '{v}' is neither a URL nor a [[link]]")

    tldr = [(n, t) for n, t in enumerate(note.lines, 1) if t.startswith(TLDR_PREFIX)]
    if len(tldr) != 1:
        rep.add(note, "FAIL", 1, "tldr", f"needs exactly one TL;DR line; found {len(tldr)}")
    else:
        n, t = tldr[0]
        if sentence_count(t[len(TLDR_PREFIX):]) != 1:
            rep.add(note, "FAIL", n, "tldr", "TL;DR must be exactly one sentence")

    titles = [s[0] for s in note.secs]
    expected = PERMANENT_SECTIONS + [DAILY_SECTION]
    if titles != expected and titles != PERMANENT_SECTIONS:
        line = note.secs[0][1] if note.secs else 1
        rep.add(note, "FAIL", line, "sections",
                f"sections must be {expected} in order; found {titles}")
    check_daily_practice(note, rep)

    mech = section(note, "Mechanics")
    if mech:
        if not any(t.strip() == TABLE_HEADER for _, t in mech[2]):
            rep.add(note, "FAIL", mech[1], "mechanics", f"Mechanics needs the table header '{TABLE_HEADER}'")
        if not any("Worked example" in t for _, t in mech[2]):
            rep.add(note, "FAIL", mech[1], "mechanics", "Mechanics needs a 'Worked example' with real numbers")

    practice = section(note, "In Practice")
    if practice:
        labeled = [n for n, t in practice[2] if BOLD_LABEL.match(t)]
        if not 2 <= len(labeled) <= 4:
            rep.add(note, "FAIL", practice[1], "in-practice",
                    f"In Practice needs 2-4 bold-labeled paragraphs; found {len(labeled)}")

    ex = section(note, "Exercises")
    if ex:
        positions = []
        for label in EXERCISE_LABELS:
            hits = [n for n, t in ex[2] if t.startswith(f"**{label}** — ")]
            if len(hits) != 1:
                rep.add(note, "FAIL", ex[1], "exercises", f"exercise '{label}' must appear exactly once; found {len(hits)}")
                continue
            positions.append(hits[0])
            text = note.lines[hits[0] - 1]
            if "Expected answer:" not in text:
                rep.add(note, "FAIL", hits[0], "exercises", f"exercise '{label}' needs an 'Expected answer:'")
        if positions != sorted(positions):
            rep.add(note, "FAIL", ex[1], "exercises", "exercises must be ordered Basic, Intermediate, Advanced")

    for start, length, lang in code_blocks(note.lines):
        if lang == "python" and length > MAX_CODE_LINES:
            rep.add(note, "FAIL", start, "code", f"inline snippet is {length} lines; max {MAX_CODE_LINES}")
        else:
            rep.add(note, "WARN", start, "code", "code block in a note; notes are code-free unless requested")

    check_length(note, rep)


def check_daily_practice(note: Note, rep: Report) -> None:
    """Permanent and chapter notes: at least MIN_DAILY_DRILLS drills, each '- **Name** — action. Track: count'."""
    daily = section(note, DAILY_SECTION)
    if not daily:
        rep.add(note, "WARN", 1, "daily-practice",
                f"no '{DAILY_SECTION}' section; add at least {MIN_DAILY_DRILLS} daily drills")
        return
    drills = [n for n, t in daily[2] if DAILY_DRILL.match(t)]
    if len(drills) < MIN_DAILY_DRILLS:
        rep.add(note, "FAIL", daily[1], "daily-practice",
                f"{DAILY_SECTION} needs at least {MIN_DAILY_DRILLS} drills formatted "
                f"'- **Name** — action. Track: count'; found {len(drills)}")


def check_length(note: Note, rep: Report) -> None:
    count = len(note.lines)
    if count > MAX_NOTE_LINES:
        rep.add(note, "FAIL", 1, "length", f"{count} lines; max {MAX_NOTE_LINES}")
    elif count > MAX_NOTE_LINES - 10:
        rep.add(note, "WARN", 1, "length", f"{count} lines; close to the {MAX_NOTE_LINES}-line limit")


def check_date_read(note: Note, rep: Report, today: date) -> None:
    raw_date = scalar(note, "date_read")
    try:
        d = datetime.strptime(raw_date, "%Y-%m-%d").date()
        if d > today:
            rep.add(note, "FAIL", note.fm["date_read"]["line"], "date", f"date_read {raw_date} is in the future")
    except ValueError:
        rep.add(note, "FAIL", note.fm["date_read"]["line"], "date", f"date_read '{raw_date}' must be YYYY-MM-DD")


def check_decision(note: Note, rep: Report) -> None:
    fm = note.fm
    for key in sorted(DECISION_KEYS - fm.keys()):
        rep.add(note, "FAIL", 1, "frontmatter", f"missing key '{key}'")
    for key in sorted(fm.keys() - DECISION_KEYS):
        rep.add(note, "FAIL", fm[key]["line"], "frontmatter", f"unexpected key '{key}'")
    if DECISION_KEYS - fm.keys():
        return

    tag_values = {v for v, _ in items(note, "tags")}
    if "decision" not in tag_values:
        rep.add(note, "FAIL", fm["tags"]["line"], "tags", "decision record needs the 'decision' tag")
    status = [v[len("status/"):] for v in tag_values if v.startswith("status/")]
    if len(status) != 1 or status[0] not in DECISION_STATUS:
        rep.add(note, "FAIL", fm["tags"]["line"], "tags",
                f"exactly one status/<open|reviewed> tag required; found {status}")
    if scalar(note, "domain") not in DECISION_DOMAINS:
        rep.add(note, "FAIL", fm["domain"]["line"], "domain", f"domain '{scalar(note, 'domain')}' not in allowed list")
    for key in ("decided", "review_by"):
        raw = scalar(note, key)
        try:
            datetime.strptime(raw, "%Y-%m-%d")
        except ValueError:
            rep.add(note, "FAIL", fm[key]["line"], "date", f"{key} '{raw}' must be YYYY-MM-DD")
    if scalar(note, "reversibility") not in REVERSIBILITY:
        rep.add(note, "FAIL", fm["reversibility"]["line"], "reversibility", f"must be one of {sorted(REVERSIBILITY)}")

    titles = [s[0] for s in note.secs]
    if len(titles) != 7 or titles[:6] != DECISION_SECTIONS or not titles[6].startswith("Review"):
        line = note.secs[0][1] if note.secs else 1
        rep.add(note, "FAIL", line, "sections",
                f"sections must be {DECISION_SECTIONS} then 'Review' in order; found {titles}")

    opts = section(note, "Options")
    if opts and not any(t.strip() == DECISION_TABLE_HEADER for _, t in opts[2]):
        rep.add(note, "FAIL", opts[1], "options", f"Options needs the table header '{DECISION_TABLE_HEADER}'")


def check_literature(note: Note, rep: Report, today: date) -> None:
    fm = note.fm
    for key in sorted(LITERATURE_KEYS - fm.keys()):
        rep.add(note, "FAIL", 1, "frontmatter", f"missing key '{key}'")
    for key in sorted(fm.keys() - LITERATURE_KEYS):
        rep.add(note, "FAIL", fm[key]["line"], "frontmatter", f"unexpected key '{key}'")
    if LITERATURE_KEYS - fm.keys():
        return

    tag_values = {v for v, _ in items(note, "tags")}
    if "literature" not in tag_values:
        rep.add(note, "FAIL", fm["tags"]["line"], "tags", "literature note needs the 'literature' tag")
    check_status_and_domain(note, rep, LITERATURE_DOMAINS)

    ltype = scalar(note, "type")
    if ltype not in LITERATURE_TYPES:
        rep.add(note, "FAIL", fm["type"]["line"], "type", f"type '{ltype}' must be one of {sorted(LITERATURE_TYPES)}")

    if not any(v.startswith(("http://", "https://")) for v, _ in items(note, "sources")):
        rep.add(note, "FAIL", fm["sources"]["line"], "sources", "sources needs a source URL")
    if not scalar(note, "author"):
        rep.add(note, "FAIL", fm["author"]["line"], "author", "author is empty")
    check_date_read(note, rep, today)

    book_like = ltype in {"book", "course"}
    required = ["Summary"]
    if book_like:
        required += ["Chapter / Section Map", "All Topics at a Glance"]
    required += ["Key Takeaways", "My Thoughts", "Permanent Notes Created", "Gaps — Notes Still to Create"]
    actual = [s[0] for s in note.secs if s[0] != "Quotes / Important Passages"]
    if actual != required:
        line = note.secs[0][1] if note.secs else 1
        rep.add(note, "FAIL", line, "sections", f"sections must be {required} in order; found {actual}")

    summ = section(note, "Summary")
    if summ:
        text = " ".join(t for _, t in summ[2] if t.strip())
        k = sentence_count(text)
        if not 2 <= k <= 4:
            rep.add(note, "FAIL", summ[1], "summary", f"Summary must be 2-4 sentences; found {k}")

    kt = section(note, "Key Takeaways")
    if kt:
        takeaways = [t for _, t in kt[2] if re.match(r"^\d+\. \S", t)]
        if not 3 <= len(takeaways) <= 5:
            rep.add(note, "FAIL", kt[1], "takeaways", f"Key Takeaways needs 3-5 numbered items; found {len(takeaways)}")

    pnc = section(note, "Permanent Notes Created")
    if pnc and not any(WIKILINK.search(t) for _, t in pnc[2]):
        rep.add(note, "FAIL", pnc[1], "permanent-notes", "Permanent Notes Created needs at least one [[link]]")

    if ltype == "course" and "Role in the vault" not in "\n".join(note.lines):
        rep.add(note, "FAIL", 1, "course-caveat",
                "course notes need a 'Role in the vault' caveat (practical courses are implementation companions)")


def check_chapter(note: Note, rep: Report, today: date, literature_by_stem: dict[str, Note]) -> None:
    """Chapter notes: one chapter of a book or course, linked from the hub literature note."""
    fm = note.fm
    for key in sorted(CHAPTER_KEYS - fm.keys()):
        rep.add(note, "FAIL", 1, "frontmatter", f"missing key '{key}'")
    for key in sorted(fm.keys() - CHAPTER_KEYS):
        rep.add(note, "FAIL", fm[key]["line"], "frontmatter", f"unexpected key '{key}'")
    if CHAPTER_KEYS - fm.keys():
        return

    tag_values = {v for v, _ in items(note, "tags")}
    for tag in ("literature", "chapter"):
        if tag not in tag_values:
            rep.add(note, "FAIL", fm["tags"]["line"], "tags", f"chapter note needs the '{tag}' tag")
    check_status_and_domain(note, rep, LITERATURE_DOMAINS)

    book = WIKILINK.fullmatch(scalar(note, "book"))
    if not book:
        rep.add(note, "FAIL", fm["book"]["line"], "book", "book must be a [[link]] to the hub literature note")
    for key in ("part", "chapter"):
        if not scalar(note, key).isdigit():
            rep.add(note, "FAIL", fm[key]["line"], key, f"{key} must be a whole number")

    if not any(v.startswith(("http://", "https://")) or WIKILINK.search(v) for v, _ in items(note, "sources")):
        rep.add(note, "FAIL", fm["sources"]["line"], "sources", "sources needs a URL or a [[link]] to the hub")
    if not scalar(note, "author"):
        rep.add(note, "FAIL", fm["author"]["line"], "author", "author is empty")
    check_date_read(note, rep, today)

    actual = [s[0] for s in note.secs if s[0] != "Quotes"]
    with_daily = CHAPTER_SECTIONS[:-1] + [DAILY_SECTION, CHAPTER_SECTIONS[-1]]
    if actual != with_daily and actual != CHAPTER_SECTIONS:
        line = note.secs[0][1] if note.secs else 1
        rep.add(note, "FAIL", line, "sections", f"sections must be {with_daily} in order; found {actual}")
    check_daily_practice(note, rep)

    summ = section(note, "Summary")
    if summ:
        k = sentence_count(" ".join(t for _, t in summ[2] if t.strip()))
        if not 2 <= k <= 4:
            rep.add(note, "FAIL", summ[1], "summary", f"Summary must be 2-4 sentences; found {k}")

    links = section(note, "Links")
    if links and not any(WIKILINK.search(t) for _, t in links[2]):
        rep.add(note, "FAIL", links[1], "links", "Links needs at least one [[link]]")

    check_length(note, rep)

    if book:
        hub = literature_by_stem.get(book.group(1).split("|")[0].strip().lower())
        hub_map = section(hub, "Chapter / Section Map") if hub else None
        stem = note.path.stem.lower()
        if hub_map and not any(stem in {m.group(1).split("|")[0].strip().lower() for m in WIKILINK.finditer(t)}
                               for _, t in hub_map[2]):
            rep.add(note, "WARN", fm["book"]["line"], "hub",
                    f"hub [[{book.group(1)}]] does not link to this chapter in its Chapter / Section Map")


def check_location(note: Note, rep: Report) -> None:
    parts = note.path.relative_to(VAULT).parts
    top = parts[0]
    allowed = SUBFOLDERS.get(top, set())
    if allowed:
        ok = len(parts) == 3 and parts[1] in allowed
        where = f"one of the subfolders {sorted(allowed)}"
    else:
        ok = len(parts) == 2
        where = "directly in the folder (no subfolder)"
    if not ok:
        rep.add(note, "FAIL", 1, "location", f"permanent note must live {where} of {top}")


def check_decision_location(note: Note, rep: Report) -> None:
    if len(note.path.relative_to(VAULT).parts) != 2:
        rep.add(note, "FAIL", 1, "location", f"decision record must sit directly in {DECISION_ROOT}/")


def check_links(note: Note, rep: Report, names: set[str]) -> None:
    for n, t in enumerate(note.lines, 1):
        for m in WIKILINK.finditer(t):
            target = m.group(1).split("|")[0].split("#")[0].strip()
            if not target:
                continue  # reported as an empty-wikilink placeholder above
            if target.endswith("/"):
                rep.add(note, "FAIL", n, "link", f"[[{target}]] points to a folder; name a file")
            elif "/" in target:
                base = VAULT / target
                if not (base.with_suffix(".md").is_file() or base.with_suffix(".py").is_file()
                        or base.is_file()):
                    rep.add(note, "FAIL", n, "link", f"[[{target}]] does not match any file")
            elif target.lower() not in names:
                rep.add(note, "FAIL", n, "link", f"unresolved wikilink [[{target}]]")


def skipped(p: Path) -> bool:
    return bool(set(p.relative_to(VAULT).parts[:-1]) & SKIP_DIRS)


def load_all() -> list[Note]:
    notes: list[Note] = []
    for root in PERMANENT_ROOTS:
        base = VAULT / root
        if base.exists():
            notes += [Note(p, "permanent") for p in sorted(base.rglob("*.md"))]
    base = VAULT / DECISION_ROOT
    if base.exists():
        notes += [Note(p, "decision") for p in sorted(base.glob("*.md"))]
    base = VAULT / LITERATURE_ROOT
    if base.exists():
        notes += [Note(p, "literature") for p in sorted(base.rglob("*.md")) if p.name not in SKIP_FILES]
    return notes


def build_incoming() -> dict[str, set[str]]:
    incoming: dict[str, set[str]] = defaultdict(set)
    for p in VAULT.rglob("*.md"):
        if skipped(p):
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            for m in WIKILINK.finditer(line):
                target = m.group(1).split("|")[0].split("#")[0].strip().split("/")[-1].lower()
                incoming[target].add(p.stem.lower())
    return incoming


def select(all_notes: list[Note], arg: str) -> list[Note]:
    if arg == "all":
        return all_notes
    target = (VAULT / arg).resolve()
    if target.is_file():
        return [n for n in all_notes if n.path.resolve() == target]
    if target.is_dir():
        return [n for n in all_notes if target in n.path.resolve().parents]
    print(f"Not found in vault: {arg}")
    sys.exit(2)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"

    all_notes = load_all()
    scope = select(all_notes, arg)
    names = {p.stem.lower() for p in VAULT.rglob("*") if p.suffix in {".md", ".py"} and not skipped(p)}
    incoming = build_incoming()
    permanent_by_stem = {n.path.stem.lower(): n for n in all_notes if n.kind == "permanent"}
    literature_by_stem = {n.path.stem.lower(): n for n in all_notes if n.kind == "literature"}
    today = date.today()
    rep = Report()

    for note in scope:
        check_common(note, rep)
        if note.fm is None:
            continue
        if note.kind == "permanent":
            check_location(note, rep)
            check_permanent(note, rep)
            stem = note.path.stem.lower()
            if not (incoming.get(stem, set()) - {stem}):
                rep.add(note, "WARN", 1, "orphan", "no other note links to this one")
            for v, n in items(note, "related"):
                m = WIKILINK.fullmatch(v)
                if not m:
                    continue
                other = permanent_by_stem.get(m.group(1).strip().lower())
                if other and stem not in {x.group(1).strip().lower() for x in
                                          (WIKILINK.fullmatch(rv) for rv, _ in items(other, "related")) if x}:
                    rep.add(note, "WARN", n, "reciprocal",
                            f"[[{m.group(1)}]] does not link back to this note")
        elif note.kind == "decision":
            check_decision_location(note, rep)
            check_decision(note, rep)
        elif scalar(note, "type") == "chapter":
            check_chapter(note, rep, today, literature_by_stem)
        else:
            check_literature(note, rep, today)
        check_links(note, rep, names)

    checked = 0
    clean = 0
    fails = warns = 0
    for note in scope:
        checked += 1
        findings = rep.by_note.get(note.rel, [])
        if not findings:
            clean += 1
            continue
        print(note.rel)
        for sev, line, rule, msg in sorted(findings, key=lambda f: (f[0] != "FAIL", f[1])):
            print(f"  {sev:<4} line {line:<4} [{rule}] {msg}")
            fails += sev == "FAIL"
            warns += sev == "WARN"
        print()

    print(f"Scanned {checked} notes: {clean} clean, {checked - clean} with findings. "
          f"Totals: {fails} FAIL, {warns} WARN.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
