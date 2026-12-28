#!/usr/bin/env python3
"""Deterministic repo checks for pokemon-leafgreen.

Enforces secret scrubbing, zero AI attribution, Markdown formatting,
writing-style rules on README.md and reference.md, and local link integrity.

Modes:
  python3 scripts/check_repo.py                  Check all tracked/doc files
  python3 scripts/check_repo.py --pre-commit     Check staged files + docs
  python3 scripts/check_repo.py --commit-msg F   Validate commit message file
  python3 scripts/check_repo.py --hook           Claude Code / Antigravity hook JSON on stdin
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOC_FILES = ("README.md", "reference.md", "rng-debugging.md")

SECRET_RE = re.compile(
    r"(?:AIza[0-9A-Za-z_-]{10,}|gh[po]_[0-9A-Za-z]{10,}|hf_[0-9A-Za-z]{10,}"
    r"|sk-[0-9A-Za-z]{10,}|AKIA[0-9A-Z]{16}|xox[bp]-[0-9A-Za-z-]{10,})"
)

ATTRIBUTION_RE = re.compile(
    r"(?:Co-Authored-By:\s*(?:Claude|Gemini|Cline|Codex|Antigravity|Copilot|GPT)"
    r"|Generated with (?:Claude Code|Gemini|Antigravity)"
    r"|\U0001f916)",
    re.I,
)

FENCED_RE = re.compile(r"```.*?```|~~~.*?~~~", re.S)
INLINE_SPAN_RE = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")
MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

PRICE_SPAN_RE = re.compile(
    r"^\s*[-+]?(?:[$]\d[\d,]*(?:\.\d+|,\d{3}|\s*/\s*\w+)|[$]\d{2,}[\d,]*(?:\.\d+)?)\s*$"
)
ISO_DATE_SPAN_RE = re.compile(r"^\s*\d{4}-\d{2}-\d{2}\s*$")
PROSE_TILDE_RE = re.compile(r"(?<![~\\/\w`])~(?=[$€£¥₹₽]?\d)")

UNCONTRACTED_NEG_RE = re.compile(
    r"\b(?:cannot|does not|is not|do not|will not|are not|did not|have not|has not|would not|could not|should not)\b",
    re.I,
)
NON_NEG_CONTRACTION_RE = re.compile(
    r"\b(?:it's|that's|there's|what's|here's|he's|she's|who's|you'll|you're|you've|they're|we're|they'll|we'll|he'll|she'll)\b",
    re.I,
)
BANNED_PROSE_WORDS_RE = re.compile(
    r"\b(?:exact|exactly|guard|guarded|delve|foster|leverage|utilize|facilitate|"
    r"empower|streamline|robust|cutting-edge|tapestry|realm|beacon|multifaceted|"
    r"meticulous|intricate|paramount|transformative|elevate|embark|supercharge|"
    r"ever-evolving|honest|honestly)\b",
    re.I,
)
BRITISH_RE = re.compile(
    r"\b(?:colour|colours|behaviour|behaviours|centre|centres|analyse|analysed|"
    r"catalogue|catalogues|cancelled|licence|programmes)\b",
    re.I,
)


def check_text_secrets_and_attribution(label: str, text: str) -> list[str]:
    errors = []
    for line_no, line in enumerate(text.splitlines(), 1):
        if SECRET_RE.search(line):
            errors.append(f"{label}:{line_no}: matches secret token prefix")
        if ATTRIBUTION_RE.search(line):
            errors.append(f"{label}:{line_no}: contains banned AI attribution")
    return errors


def check_doc_prose(path: Path) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8", errors="replace")
    rel = path.relative_to(REPO_ROOT).as_posix()

    errors.extend(check_text_secrets_and_attribution(rel, text))

    # Strip fenced code blocks while keeping line numbers aligned.
    def blank_fenced(match: re.Match) -> str:
        return "\n" * match.group(0).count("\n")

    no_fenced = FENCED_RE.sub(blank_fenced, text)

    for line_no, line in enumerate(no_fenced.splitlines(), 1):
        for span_m in INLINE_SPAN_RE.finditer(line):
            span = span_m.group(1)
            if "\\$" in span:
                errors.append(f"{rel}:{line_no}: escaped $ inside backticks (`{span}`)")
            elif PRICE_SPAN_RE.match(span):
                errors.append(f"{rel}:{line_no}: plain price inside backticks (`{span}`)")
            elif ISO_DATE_SPAN_RE.match(span):
                errors.append(f"{rel}:{line_no}: plain date inside backticks (`{span}`)")

        # Remove inline code spans and markdown link targets before prose checks.
        plain = INLINE_SPAN_RE.sub("", line)
        plain = re.sub(r"\]\([^)]+\)", "]()", plain)
        plain = re.sub(r"https?://\S+", "", plain)

        if PROSE_TILDE_RE.search(plain):
            errors.append(f"{rel}:{line_no}: numeric tilde (~) in prose")
        for m in UNCONTRACTED_NEG_RE.finditer(plain):
            errors.append(f"{rel}:{line_no}: contract negative '{m.group(0)}'")
        for m in NON_NEG_CONTRACTION_RE.finditer(plain):
            errors.append(f"{rel}:{line_no}: expand non-negative contraction '{m.group(0)}'")
        for m in BANNED_PROSE_WORDS_RE.finditer(plain):
            errors.append(f"{rel}:{line_no}: banned prose word '{m.group(0)}'")
        for m in BRITISH_RE.finditer(plain):
            errors.append(f"{rel}:{line_no}: use American spelling instead of '{m.group(0)}'")

    # Verify relative markdown links exist.
    for m in MD_LINK_RE.finditer(no_fenced):
        target = m.group(1).strip().split("#")[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{rel}: broken local link '{target}'")

    return errors


def check_structure() -> list[str]:
    errors = []
    readme = REPO_ROOT / "README.md"
    ref = REPO_ROOT / "reference.md"
    if not readme.exists():
        errors.append("missing README.md")
    else:
        rtxt = readme.read_text(encoding="utf-8")
        if "reference.md" not in rtxt:
            errors.append("README.md must link to reference.md")
    if not ref.exists():
        errors.append("missing reference.md")
    else:
        ftxt = ref.read_text(encoding="utf-8")
        if "## Sources" not in ftxt:
            errors.append("reference.md must include a '## Sources' section")
    return errors


def list_repo_files(staged_only: bool) -> list[Path]:
    cmd = ["git", "diff", "--cached", "--name-only", "--diff-filter=ACM"] if staged_only else ["git", "ls-files"]
    res = subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True, text=True)
    paths = [REPO_ROOT / p for p in res.stdout.splitlines() if p.strip()]
    if not paths:
        paths = [
            p for p in REPO_ROOT.rglob("*")
            if p.is_file() and ".git" not in p.parts
        ]
    return paths


def check_all(staged_only: bool = False) -> list[str]:
    errors = check_structure()
    seen = set()
    for p in list_repo_files(staged_only):
        if not p.exists() or p in seen:
            continue
        seen.add(p)
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel in DOC_FILES:
            errors.extend(check_doc_prose(p))
        elif p.suffix in {".md", ".txt", ".json", ".sh", ".py"} and rel != "scripts/check_repo.py":
            errors.extend(check_text_secrets_and_attribution(rel, p.read_text(encoding="utf-8", errors="replace")))

    for name in DOC_FILES:
        dp = REPO_ROOT / name
        if dp.exists() and dp not in seen:
            errors.extend(check_doc_prose(dp))
    return errors


def run_commit_msg(msg_file: str) -> int:
    text = Path(msg_file).read_text(encoding="utf-8", errors="replace")
    errors = check_text_secrets_and_attribution("commit-msg", text)
    if errors:
        sys.stderr.write("Commit message blocked:\n- " + "\n- ".join(errors) + "\n")
        return 1
    return 0


def run_hook() -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0
    tool_input = payload.get("tool_input") or (payload.get("toolCall") or {}).get("args") or {}
    fpath = str(tool_input.get("file_path") or tool_input.get("Path") or tool_input.get("path") or "")
    if fpath and Path(fpath).name not in DOC_FILES:
        return 0
    errors = check_all(staged_only=False)
    if errors:
        msg = "pokemon-leafgreen repo check failed:\n- " + "\n- ".join(errors[:15])
        if "tool_name" in payload:
            print(json.dumps({"decision": "block", "reason": msg}))
        else:
            sys.stderr.write(msg + "\n")
            return 2
    return 0


def main() -> int:
    args = sys.argv[1:]
    if args == ["--hook"]:
        return run_hook()
    if len(args) == 2 and args[0] == "--commit-msg":
        return run_commit_msg(args[1])
    staged = args == ["--pre-commit"]
    errors = check_all(staged_only=staged)
    if errors:
        sys.stderr.write("Repo checks failed:\n- " + "\n- ".join(errors) + "\n")
        return 1
    print("pokemon-leafgreen repo checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
