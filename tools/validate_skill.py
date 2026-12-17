#!/usr/bin/env python3
"""Read-only structural check for a skill snapshot; Python 3, standard library."""
import argparse
import hashlib
import re
import string
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

CORE = ("SKILL.md", "OPERATING_MANUAL.md", "USER_INTERFACE.md")
LINK_START = re.compile(r"(?<!\\)!?\[(?:\\.|[^\]\\\n])*\]\(\s*")
LINK_END = re.compile(r'''(?:\s+(?:"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\((?:\\.|[^()\\])*\)))?\s*\)''')
OMIT = {".git", "__pycache__"}
# OS metadata: excluded from the fingerprint and reported so it can be removed.
JUNK_DIRS = {"__MACOSX"}
JUNK_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}
LIST_ITEM = re.compile(r"^\s{0,3}(?:[-*+]|\d{1,9}[.)])(?:\s|$)")
CHECKED = ("Checks: core presence and direct routing (unless approved single-file), readable UTF-8 Markdown, "
           "basic SKILL.md metadata, single-line inline local links outside code and HTML comments "
           "(nested list items included), TEST_CASES.md presence (warning only), OS metadata files (warning).")
NOT_CHECKED = ("Not checked: full Markdown/YAML validity, reference-style, autolink and multi-line links, "
               "links in indented code blocks (warning), anchors and external targets, unlinked dependencies, "
               "platform metadata limits, semantics or execution. Auditor review required.")


def is_junk(rel):
    return any(part in JUNK_DIRS for part in rel.parts) or rel.name in JUNK_FILES or rel.name.startswith("._")


def inline_targets(line):
    """Read single-line inline destinations, respecting balanced/escaped parentheses."""
    for match in LINK_START.finditer(line):
        start = pos = match.end()
        if line[start:start + 1] == "<":
            angle = re.match(r"<((?:\\.|[^<>\\])*)>", line[start:])
            if not angle:
                continue
            target = angle[1]
            pos += angle.end()
        else:
            depth = 0
            while pos < len(line):
                char = line[pos]
                if char == "\\" and pos + 1 < len(line) and line[pos + 1] in string.punctuation:
                    pos += 2
                    continue
                if char.isspace() or (char == ")" and not depth):
                    break
                if char == "(":
                    depth += 1
                elif char == ")":
                    depth -= 1
                pos += 1
            if depth:
                continue
            target = line[start:pos]
        if LINK_END.match(line, pos):
            yield re.sub(r"\\([" + re.escape(string.punctuation) + r"])", r"\1", target), line[match.start()] == "!"


def prose_lines(body, skipped=None, notes=None):
    """Conservative single-line prose scanner; not a full Markdown parser.

    After a blank line or other code, an indented line is code: 4+ columns
    outside lists, 8+ columns inside a list (4-7 columns is nested list
    content). HTML comments are blanked. Skipped indented-code lines go to
    `skipped`; the start line of an unclosed HTML comment goes to `notes`.
    """
    fence, comment, in_list, prev_blank, prev_code = None, False, False, True, False
    comment_start = 0
    for n, line in enumerate(body.splitlines(), 1):
        mark = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if fence:
            if mark and mark[1][0] == fence[0] and len(mark[1]) >= len(fence) and not mark[2].strip():
                fence = None
            continue
        if mark and not comment:
            fence = mark[1]
            prev_blank = prev_code = False
            continue
        blank = not line.strip()
        expanded = line.expandtabs(4)
        width = len(expanded) - len(expanded.lstrip())
        indented = width >= 4
        is_code = width >= 8 if in_list else indented
        if not comment and is_code and (prev_blank or prev_code):
            prev_code, prev_blank = True, False
            if skipped is not None:
                skipped.append((n, line))
            continue
        if not comment:
            if LIST_ITEM.match(line):
                in_list = True
            elif not blank and not indented:
                in_list = False
        prev_blank, prev_code = blank, False
        # Pair equal-length backtick runs; unmatched runs remain literal.
        ticks = list(re.finditer(r"(?<!\\)`+", line))
        i = 0
        while i < len(ticks):
            left = ticks[i]
            right = next((j for j in range(i + 1, len(ticks)) if len(ticks[j][0]) == len(left[0])), None)
            if right is None:
                i += 1
                continue
            end = ticks[right].end()
            line = line[:left.start()] + " " * (end - left.start()) + line[end:]
            i = right + 1
        # Blank HTML comments, including ones spanning lines.
        out, pos = [], 0
        while pos < len(line):
            if comment:
                end = line.find("-->", pos)
                if end < 0:
                    out.append(" " * (len(line) - pos))
                    break
                out.append(" " * (end + 3 - pos))
                pos, comment = end + 3, False
            else:
                start = line.find("<!--", pos)
                if start < 0:
                    out.append(line[pos:])
                    break
                out.append(line[pos:start])
                pos, comment, comment_start = start, True, n
        yield n, "".join(out)
    if comment and notes is not None:
        notes.append(comment_start)


def metadata_issues(front):
    issues = []
    for key in ("name", "description"):
        matches = list(re.finditer(rf"^{key}:[ \t]*(.*)$", front, re.M))
        if len(matches) != 1:
            issues.append(f"SKILL.md: missing or duplicate {key}")
            continue
        value = matches[0][1].strip()
        if value in ("", "''", '""', "null", "~") or value.startswith(("[", "{")):
            issues.append(f"SKILL.md: empty or non-scalar {key}")
        elif value[0] in ("'", '"') and value[-1] != value[0]:
            issues.append(f"SKILL.md: unterminated quoted {key}")
        elif key == "name" and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value.strip("'\"")):
            issues.append("SKILL.md: name must be lowercase kebab-case")
        elif key == "description" and re.fullmatch(r"[|>][1-9+-]{0,2}", value):
            remainder = front[matches[0].end():].splitlines()
            first = next((line for line in remainder[1:] if line.strip()), "")
            if not first.startswith((" ", "\t")):
                issues.append("SKILL.md: empty block description")
    return issues


def validate(root, single_file=False):
    root = Path(root).resolve()
    issues, unchecked = [], []
    digest = hashlib.sha256()
    files, routes, linked = {}, set(), set()
    if not root.is_dir():
        return ["Skill directory does not exist"], [], None
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if any(part in OMIT for part in rel.parts):
            continue
        if is_junk(rel):
            if path.is_file():
                unchecked.append(f"{rel.as_posix()}: OS metadata file excluded from fingerprint; remove from snapshot")
            continue
        if path.is_symlink():
            issues.append(f"{rel}: symbolic link; include actual dependency in snapshot")
        elif path.is_file():
            try:
                data = path.read_bytes()
                files[rel.as_posix()] = data
                digest.update(rel.as_posix().encode() + b"\0" + hashlib.sha256(data).digest())
            except OSError as exc:
                issues.append(f"{rel}: unreadable: {exc}")
    for name in CORE[:1] if single_file else CORE:
        if not files.get(name, b"").strip():
            issues.append(f"{name}: missing or empty")
    for name, data in files.items():
        if not name.lower().endswith(".md"):
            continue
        try:
            body = data.decode("utf-8-sig")
        except UnicodeError:
            issues.append(f"{name}: not valid UTF-8")
            continue
        if not body.strip():
            issues.append(f"{name}: empty Markdown")
        if name == "SKILL.md":
            front = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", body, re.S)
            if not front:
                issues.append("SKILL.md: missing or unclosed frontmatter")
            else:
                issues.extend(metadata_issues(front.group(1)))
                # Exclude frontmatter from navigation checks, retain line numbers.
                body = "\n" * body[:front.end()].count("\n") + body[front.end():]
        skipped, notes = [], []
        lines = list(prose_lines(body, skipped, notes))
        for n in notes:
            issues.append(f"{name}:{n}: unclosed HTML comment hides the rest of the file")
        for n, line in skipped:
            if any(True for _ in inline_targets(line)):
                unchecked.append(f"{name}:{n}: link in indented code block not checked")
        for n, line in lines:
            for target, image in inline_targets(line):
                try:
                    url = urlsplit(target)
                except ValueError:
                    issues.append(f"{name}:{n}: malformed link {target}")
                    continue
                if url.scheme or url.netloc or not url.path:
                    unchecked.append(f"{name}:{n}: {target}")
                    continue
                rel_path = (root / name).parent / unquote(url.path)
                try:
                    local = rel_path.resolve().relative_to(root).as_posix()
                except (ValueError, OSError, RuntimeError):
                    issues.append(f"{name}:{n}: dependency outside snapshot: {target}")
                    continue
                if local not in files and not any(p.startswith(local.rstrip("/") + "/") for p in files):
                    issues.append(f"{name}:{n}: missing link target {target}")
                elif local in files:
                    if local != name:
                        linked.add(local)
                    if name == "SKILL.md" and not image:
                        routes.add(local)
                if url.fragment:
                    unchecked.append(f"{name}:{n}: anchor {target}")
    if not single_file:
        for name in CORE[1:]:
            if name in files and name not in routes:
                issues.append(f"SKILL.md: missing direct Markdown route to {name}")
    if "TEST_CASES.md" not in files:
        unchecked.append("TEST_CASES.md not found: confirm an approved equivalent test-case file exists (required for acceptance)")
    for name in sorted(set(files) - linked - {"SKILL.md", "README.md", "LICENSE"}):
        unchecked.append(f"no supported inbound link: {name} (review whether needed)")
    return issues, unchecked, digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="Directory containing only the skill snapshot")
    parser.add_argument("--single-file", action="store_true", help="Existing approved single-file architecture only")
    args = parser.parse_args()
    issues, unchecked, version = validate(args.root, args.single_file)
    print("FAIL" if issues else "PASS (supported structural checks only)")
    print(f"Snapshot SHA-256: {version or 'unavailable'}")
    for item in issues:
        print(f"- {item}")
    for item in unchecked:
        print(f"WARNING: {item}")
    # Canonical list of validator coverage; documentation points here rather than repeating it.
    print(CHECKED)
    print(NOT_CHECKED)
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
