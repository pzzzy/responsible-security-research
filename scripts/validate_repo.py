#!/usr/bin/env python3
"""Offline publication-safety validator; performs no network I/O."""
from __future__ import annotations
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["README.md", "LICENSE", "SECURITY.md", "CONTRIBUTING.md", "docs/ETHICS_AND_SCOPE.md", "docs/EVIDENCE_TAXONOMY.md"]
REQUIRED_META = ("title", "evidence_class", "status", "authorization", "data_handling", "stop_condition")
LINK_RE = re.compile(r"(?<!!)\[[^]]+\]\(([^)]+)\)")
# Block operational/private markers. Words are assembled to avoid self-triggering.
FORBIDDEN = ("bug" + "crowd.com/submissions/", "hacker" + "one.com/reports/", "BEGIN " + "PRIVATE KEY", "xox" + "b-", "sk_" + "live_")
CRED_PATTERNS = (
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
    re.compile(r"ghp_[0-9A-Za-z]{30,}"),
    re.compile(r"sk-[0-9A-Za-z]{20,}"),
)
ALLOWED_FIXTURE_TOKEN = "FAKE_TEST_CREDENTIAL_DO_NOT_USE_00000000"

def text_files(root=ROOT):
    for p in sorted(root.rglob("*")):
        if p.is_file() and ".git" not in p.parts and p.suffix.lower() in {".md", ".py", ".js", ".json", ".yml", ".yaml", ""}:
            yield p

def validate(root=ROOT):
    errors=[]
    for rel in REQUIRED:
        if not (root/rel).is_file(): errors.append(f"missing required file: {rel}")
    cases=sorted((root/"case-studies").glob("*.md")) if (root/"case-studies").exists() else []
    if len(cases) < 6: errors.append(f"expected at least 6 case studies, found {len(cases)}")
    for p in cases:
        data=p.read_text(encoding="utf-8")
        if not data.startswith("---\n"): errors.append(f"{p.relative_to(root)}: missing front matter"); continue
        front=data.split("---",2)[1]
        for key in REQUIRED_META:
            if not re.search(rf"(?m)^{re.escape(key)}:\s*\S", front): errors.append(f"{p.relative_to(root)}: missing {key}")
    for p in text_files(root):
        data=p.read_text(encoding="utf-8", errors="replace")
        rel=p.relative_to(root)
        low=data.lower()
        for marker in FORBIDDEN:
            if marker.lower() in low: errors.append(f"{rel}: forbidden sensitive marker")
        for pattern in CRED_PATTERNS:
            if pattern.search(data): errors.append(f"{rel}: credential-like value")
        if p.parts[-2:-1] == ("fixtures",) and "SYNTHETIC FIXTURE" not in data:
            errors.append(f"{rel}: fixture lacks safety label")
        if p.suffix == ".md":
            for target in LINK_RE.findall(data):
                target=target.split("#",1)[0]
                if not target or re.match(r"^[a-z]+://", target): continue
                if not (p.parent/target).resolve().exists(): errors.append(f"{rel}: broken link {target}")
    fixture=(root/"fixtures/synthetic_bundle.js")
    if fixture.exists() and ALLOWED_FIXTURE_TOKEN not in fixture.read_text(): errors.append("synthetic token fixture missing")
    return errors

def main():
    errors=validate()
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s))")
        for e in errors: print(f"- {e}")
        return 1
    count=sum(1 for _ in text_files())
    cases=len(list((ROOT/"case-studies").glob("*.md")))
    print(f"VALIDATION PASSED: {count} text files checked; {cases} case studies; 0 errors")
    return 0

if __name__ == "__main__": raise SystemExit(main())
