#!/usr/bin/env python3
"""Audit public workspace text for likely privacy leaks and instruction bloat."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".toml", ".py", ".ps1", ".sh"}
EXCLUDED_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}


@dataclass(frozen=True)
class Finding:
    severity: str
    path: Path
    line: int
    code: str
    excerpt: str


PATTERNS = (
    ("error", "private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("error", "api-secret", re.compile(r"(?i)\b(?:api[_ -]?key|access[_ -]?token|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}")),
    ("error", "token-prefix", re.compile(r"\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,})\b")),
    ("error", "email", re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)),
    ("error", "windows-user-path", re.compile(r"(?i)\b[A-Z]:\\Users\\[^\\\s`]+")),
    ("error", "unix-user-path", re.compile(r"/(?:Users|home)/[^/\s`]+")),
    ("warning", "placeholder", re.compile(r"<[^>\r\n]{1,80}>|YYYY-MM-DD")),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="+", type=Path, help="Files or directories to audit")
    parser.add_argument("--deny-term", action="append", default=[], help="Project-specific term that must not appear")
    parser.add_argument("--strict-placeholders", action="store_true", help="Treat unresolved placeholders as errors")
    parser.add_argument("--max-instruction-bytes", type=int, default=32768)
    parser.add_argument("--warn-instruction-bytes", type=int, default=24576)
    return parser.parse_args()


def iter_files(targets: list[Path]) -> list[Path]:
    files: set[Path] = set()
    self_path = Path(__file__).resolve()
    for target in targets:
        resolved = target.resolve()
        if resolved.is_file():
            candidates = [resolved]
        elif resolved.is_dir():
            candidates = [p for p in resolved.rglob("*") if p.is_file()]
        else:
            raise FileNotFoundError(f"Target does not exist: {target}")
        for path in candidates:
            if path.resolve() == self_path:
                continue
            if any(part in EXCLUDED_DIRS for part in path.parts):
                continue
            if path.suffix.lower() in TEXT_SUFFIXES:
                files.add(path)
    return sorted(files)


def audit_file(path: Path, args: argparse.Namespace) -> list[Finding]:
    findings: list[Finding] = []
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [Finding("error", path, 0, "encoding", "not valid UTF-8")]

    for line_number, line in enumerate(text.splitlines(), start=1):
        for severity, code, pattern in PATTERNS:
            if not pattern.search(line):
                continue
            actual_severity = "error" if code == "placeholder" and args.strict_placeholders else severity
            findings.append(Finding(actual_severity, path, line_number, code, line.strip()[:180]))
        lowered = line.casefold()
        for term in args.deny_term:
            if term and term.casefold() in lowered:
                findings.append(Finding("error", path, line_number, "denied-term", line.strip()[:180]))

    if "AGENTS" in path.name.upper():
        size = len(text.encode("utf-8"))
        if size > args.max_instruction_bytes:
            findings.append(Finding("error", path, 0, "instruction-size", f"{size} bytes"))
        elif size > args.warn_instruction_bytes:
            findings.append(Finding("warning", path, 0, "instruction-size", f"{size} bytes"))
    return findings


def main() -> int:
    args = parse_args()
    try:
        files = iter_files(args.targets)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    findings = [finding for path in files for finding in audit_file(path, args)]
    for finding in findings:
        location = f"{finding.path}:{finding.line}" if finding.line else str(finding.path)
        print(f"{finding.severity.upper()} {finding.code} {location} :: {finding.excerpt}")

    errors = sum(f.severity == "error" for f in findings)
    warnings = sum(f.severity == "warning" for f in findings)
    print(f"Scanned {len(files)} files: {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
