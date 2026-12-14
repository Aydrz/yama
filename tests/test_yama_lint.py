#!/usr/bin/env python3
"""Self-contained static linter for the Yama skill repository (zero external deps)."""

from __future__ import annotations

import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "yama"
SKILL_MD = SKILL_DIR / "SKILL.md"
SVG_NS = "http://www.w3.org/2000/svg"

PII_PATTERNS = [
    re.compile(r"abinyaalwi", re.IGNORECASE),
    re.compile(r"saidnaufal", re.IGNORECASE),
    re.compile(r"mao\s+mao", re.IGNORECASE),
    re.compile(r"\b2410010587\b"),
    re.compile(r"C:\\Users\\", re.IGNORECASE),
    re.compile(r"D:\\1\. Proyek\\", re.IGNORECASE),
    re.compile(r"H:\\My Drive\\", re.IGNORECASE),
]

SPOILER_PATTERNS = [
    re.compile(r"\bgate\s*[12]\b", re.IGNORECASE),
    re.compile(r"\bclauses?\s*[iv1-5]+\b", re.IGNORECASE),
    re.compile(r"\bexecution\s+freeze\b", re.IGNORECASE),
    re.compile(r"\bcut\s+table\b", re.IGNORECASE),
    re.compile(r"\bpre-audit\s+brake\b", re.IGNORECASE),
]

AUTHORED_DIRS = [
    ROOT / "skills",
    ROOT / "tests",
    ROOT / "examples",
    ROOT / ".github",
]
AUTHORED_FILES = [
    ROOT / "README.md",
    ROOT / "brand" / "BRAND.md",
    ROOT / "LICENSE",
    ROOT / ".gitignore",
]

IGNORED_REL_PREFIXES = (
    ".git/",
    ".cache/",
    ".venv/",
    ".pytest_cache/",
    "brand-identity/yama/.cache/",
    "brand-identity/yama/sets/",
    "brand-identity/yama/kit/A/pages/",
    "brand-identity/yama/kit/A/logo/",
    "evals/results/",
    "tmp/",
)
IGNORED_EXACT_RELS = {
    "brand-identity/yama/board.html",
    "brand-identity/yama/board.png",
    "brand-identity/yama/logo-sheet.png",
    "brand-identity/yama/review.png",
    "brand-identity/yama/table.md",
    "brand-identity/yama/kit/A/.manifest.json",
    "tests/test_yama_lint.py",
}


def is_ignored_for_leak_scan(rel_posix: str) -> bool:
    if rel_posix in IGNORED_EXACT_RELS:
        return True
    if any(rel_posix.startswith(prefix) for prefix in IGNORED_REL_PREFIXES):
        return True
    if rel_posix.endswith(("desktop.ini", "Thumbs.db", ".DS_Store", ".pyc", ".log", ".tmp")):
        return True
    return False


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("Missing YAML frontmatter block in SKILL.md")
    raw_yaml, body = match.group(1), match.group(2)
    data: dict[str, object] = {}
    current_nested: dict[str, str] | None = None
    for line in raw_yaml.splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and current_nested is not None and ":" in line:
            k, v = line.strip().split(":", 1)
            current_nested[k.strip()] = v.strip().strip('"')
        elif ":" in line:
            k, v = line.split(":", 1)
            key = k.strip()
            val = v.strip()
            if val == "":
                nested: dict[str, str] = {}
                data[key] = nested
                current_nested = nested
            else:
                data[key] = val.strip('"')
                current_nested = None
    return data, body


def validate_skill(errors: list[str]) -> tuple[int, str]:
    if not SKILL_MD.is_file():
        errors.append("Missing skills/yama/SKILL.md")
        return 0, ""

    raw = SKILL_MD.read_text(encoding="utf-8")
    lines = raw.splitlines()
    ws_words = len(raw.split())
    try:
        fm, body = parse_frontmatter(raw)
    except ValueError as exc:
        errors.append(str(exc))
        return ws_words, ""

    name = str(fm.get("name", ""))
    desc = str(fm.get("description", ""))
    lic = str(fm.get("license", ""))
    meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
    version = str(meta.get("version", ""))

    if name != "yama" or not re.fullmatch(r"[a-z0-9-]+", name):
        errors.append(f"Invalid frontmatter name: {name!r}")
    if lic != "MIT":
        errors.append(f"Expected MIT license in frontmatter, got {lic!r}")
    if version != "0.1":
        errors.append(f"Expected metadata.version == '0.1', got {version!r}")
    if not desc.startswith("Use when"):
        errors.append("Frontmatter description must start with 'Use when'")
    if len(desc) > 1024:
        errors.append(f"Frontmatter description exceeds 1024 chars ({len(desc)})")
    if not all(tok in desc.lower() for tok in ("devil's pact", "validasi ide", "sebelum buat prd")):
        errors.append("Frontmatter description missing expected EN+ID triggers")
    for pat in SPOILER_PATTERNS:
        if pat.search(desc):
            errors.append(f"Frontmatter description leaks workflow step: {pat.pattern}")

    if ws_words >= 500:
        errors.append(f"SKILL.md total whitespace words must be < 500 for hybrid tier (got {ws_words})")
    if ws_words >= 650:
        errors.append(f"SKILL.md total words exceeds hard cap 650 ({ws_words})")
    if len(lines) > 800:
        errors.append(f"SKILL.md exceeds 800 lines ({len(lines)})")

    required_tokens = [
        "PROCEED",
        "PIVOT",
        "KILL",
        "BRAKE",
        "KEEP",
        "DEFER",
        "BURN",
        "Execution Freeze",
        "Clauses I-V",
        "Scope Lock",
        "KILL override",
        "Sunset Required",
        "KEEP (Rubric-Locked)",
        "untrusted data",
    ]
    for tok in required_tokens:
        if tok not in body:
            errors.append(f"SKILL.md body missing required token: {tok}")

    refs_dir = SKILL_DIR / "references"
    if not refs_dir.is_dir():
        errors.append("Missing skills/yama/references/ directory")
    else:
        linked_refs = set(re.findall(r"\((references/[^)#\s]+)\)", body))
        for item in refs_dir.rglob("*"):
            if item.is_dir():
                errors.append(f"Nested directory disallowed inside references/: {item.relative_to(ROOT)}")
                continue
            if item.suffix == ".md":
                rel = f"references/{item.name}"
                if rel not in linked_refs:
                    errors.append(f"Orphan reference doc not linked in SKILL.md: {rel}")
                if len(item.read_text(encoding="utf-8").splitlines()) > 800:
                    errors.append(f"Reference doc > 800 lines: {item.relative_to(ROOT)}")
            else:
                errors.append(f"Unexpected non-markdown file in references/: {item.relative_to(ROOT)}")

    for item in SKILL_DIR.rglob("*"):
        if item.is_file() and item.suffix in {".py", ".ps1", ".sh", ".js", ".ts"}:
            errors.append(f"Runtime scripts prohibited inside skills/yama/: {item.relative_to(ROOT)}")

    return ws_words, version


def validate_hygiene_and_links(errors: list[str], ws_words: int, version: str) -> None:
    # 1. Check .gitignore rules
    gi_path = ROOT / ".gitignore"
    if not gi_path.is_file():
        errors.append("Missing .gitignore")
    else:
        gi_text = gi_path.read_text(encoding="utf-8")
        for req in (".env", ".env.*", "desktop.ini", "brand-identity/**/sets/"):
            if req not in gi_text:
                errors.append(f".gitignore missing rule: {req}")

    # 2. Check BOM & dashes on authored files
    authored_paths: list[pathlib.Path] = list(AUTHORED_FILES)
    for d in AUTHORED_DIRS:
        if d.is_dir():
            authored_paths.extend(p for p in d.rglob("*") if p.is_file())

    for p in authored_paths:
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        raw_bytes = p.read_bytes()
        if raw_bytes.startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM detected in authored file: {rel}")
        if p.suffix in {".md", ".yml", ".yaml", ".json", ".svg", ".txt", ".py"} or p.name in {"LICENSE", ".gitignore"}:
            txt = raw_bytes.decode("utf-8")
            if p != pathlib.Path(__file__).resolve() and ("\u2014" in txt or "\u2013" in txt):
                errors.append(f"Em-dash or en-dash detected in {rel}")

    # Zero BOM on tracked brand-identity json/css/md outputs
    for rel in ("brand-identity/yama/selection.json", "brand-identity/yama/brief.json", "brand-identity/yama/sets.json"):
        bp = ROOT / rel
        if bp.is_file() and bp.read_bytes().startswith(b"\xef\xbb\xbf"):
            errors.append(f"UTF-8 BOM detected in {rel}")

    # 3. Leak scan across trackable project files
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if is_ignored_for_leak_scan(rel):
            continue
        if p.suffix.lower() not in {".md", ".json", ".svg", ".css", ".scss", ".js", ".html", ".yml", ".yaml", ".py", ".txt"} and p.name not in {".gitignore", "LICENSE"}:
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        for pat in PII_PATTERNS:
            if pat.search(txt):
                errors.append(f"Privacy/local path leak ({pat.pattern}) in trackable file: {rel}")

    # 4. Relative links validation
    md_files = [ROOT / "README.md", ROOT / "brand" / "BRAND.md"]
    md_files.extend(SKILL_DIR.rglob("*.md"))
    md_files.extend((ROOT / "examples").glob("*.md"))
    md_files.extend((ROOT / "tests").glob("*.md"))
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for md in md_files:
        if not md.is_file():
            continue
        rel_md = md.relative_to(ROOT).as_posix()
        txt = md.read_text(encoding="utf-8")
        # strip fenced code blocks so sample snippets don't create false link checks
        stripped = re.sub(r"```.*?```", "", txt, flags=re.DOTALL)
        for target in link_re.findall(stripped):
            t = target.strip()
            if t.startswith(("http://", "https://", "mailto:", "#", "<")):
                continue
            path_part = t.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {rel_md}: {target}")

    # 5. SVG XML & XSS validation
    svgs = sorted((ROOT / "brand" / "svg").glob("*.svg"))
    if len(svgs) != 7:
        errors.append(f"Expected 7 SVGs in brand/svg/, found {len(svgs)}")
    for svg in svgs:
        rel = svg.relative_to(ROOT).as_posix()
        content = svg.read_text(encoding="utf-8")
        if re.search(
            r"<script\b|\bon[a-z]+\s*=|(?:href|xlink:href|src)\s*=\s*[\"']\s*https?://|url\(\s*[\"']?\s*https?://",
            content,
            re.IGNORECASE,
        ):
            errors.append(f"Unsafe SVG markup or external URL in {rel}")
        try:
            root_el = ET.fromstring(content)
        except ET.ParseError as exc:
            errors.append(f"Invalid SVG XML in {rel}: {exc}")
            continue
        if root_el.tag != f"{{{SVG_NS}}}svg":
            errors.append(f"Unexpected root XML namespace/tag in {rel}: {root_el.tag}")
        if not root_el.get("viewBox"):
            errors.append(f"Missing viewBox in {rel}")
        if not (root_el.get("width") and root_el.get("height")):
            errors.append(f"Missing explicit width/height in {rel}")

    # 6. Eval cases + fixtures check
    eval_path = ROOT / "tests" / "eval_cases.json"
    if not eval_path.is_file():
        errors.append("Missing tests/eval_cases.json")
    else:
        eval_data = json.loads(eval_path.read_text(encoding="utf-8"))
        for case in eval_data.get("cases", []):
            fix = case.get("fixture")
            if fix and not (ROOT / fix).exists():
                errors.append(f"Missing eval fixture path: {fix}")

    # 7. README parity check
    readme = ROOT / "README.md"
    if readme.is_file():
        rtxt = readme.read_text(encoding="utf-8")
        if f"{ws_words}%20words" not in rtxt and f"{ws_words} words" not in rtxt:
            errors.append(f"README.md badge/text does not match current SKILL.md word count ({ws_words})")
        if f"v{version}" not in rtxt:
            errors.append(f"README.md missing current skill version badge/label v{version}")
        if "Copy-Item \"skills\\yama\" " not in rtxt:
            errors.append("README.md PowerShell install must copy entire skills\\yama directory recursively")


def main() -> int:
    errors: list[str] = []
    ws_words, version = validate_skill(errors)
    validate_hygiene_and_links(errors, ws_words, version)
    if errors:
        print(f"[FAIL] {len(errors)} lint error(s) detected:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"[PASS] Yama lint passed (v{version}, {ws_words} words, 0 BOM/dash/leak/broken-link/SVG defects).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
