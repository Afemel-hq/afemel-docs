"""Check documentation structure and local links using only Python's stdlib.

This complements, rather than replaces, `mkdocs build --strict`.
Run from any directory with `python path/to/scripts/check_docs.py`.
"""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
errors = []
required = ["mkdocs.yml", "requirements.txt", "README.md", ".github/workflows/docs.yml"]
for name in required:
    if not (ROOT / name).is_file():
        errors.append(f"Missing required file: {name}")

config = (ROOT / "mkdocs.yml").read_text()
nav = re.findall(r":\s+([\w/.-]+\.md)\s*$", config, re.M)
pages = sorted(DOCS.rglob("*.md"))
if len(nav) != len(set(nav)):
    errors.append("Duplicate navigation page")
for entry in nav:
    if not (DOCS / entry).is_file():
        errors.append(f"Missing navigation target: {entry}")
for page in pages:
    if page.relative_to(DOCS).as_posix() not in nav:
        errors.append(f"Page missing from navigation: {page.relative_to(DOCS)}")

def without_code(text):
    return re.sub(r"```[^\n]*\n.*?```", "", text, flags=re.S)

def headings(path):
    result = set()
    counts = {}
    for label in re.findall(r"^#{1,6}\s+(.+)$", without_code(path.read_text()), re.M):
        slug = re.sub(r"[^\w\s-]", "", label.lower()).strip()
        slug = re.sub(r"[-\s]+", "-", slug)
        n = counts.get(slug, 0)
        counts[slug] = n + 1
        result.add(slug if n == 0 else f"{slug}_{n}")
    return result

link_count = 0
for page in [*pages, ROOT / "README.md"]:
    content = page.read_text()
    if page in pages and len(re.findall(r"^#\s+", content, re.M)) != 1:
        errors.append(f"Expected one top-level heading: {page.name}")
    if content.count("```") % 2:
        errors.append(f"Unclosed fenced code block: {page.name}")
    for raw in re.findall(r"\]\(([^)]+)\)", without_code(content)):
        target = urlsplit(raw)
        if target.scheme or target.netloc:
            continue
        link_count += 1
        path = (page.parent / unquote(target.path)).resolve() if target.path else page
        if not path.exists():
            errors.append(f"Broken link in {page.relative_to(ROOT)}: {raw}")
        elif target.fragment and path.suffix == ".md" and unquote(target.fragment) not in headings(path):
            errors.append(f"Missing heading in {page.relative_to(ROOT)}: {raw}")

for svg in DOCS.rglob("*.svg"):
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        errors.append(f"Invalid SVG {svg.name}: {exc}")

for asset in ["assets/stylesheets/afemel.css", "assets/architecture.svg"]:
    if not (DOCS / asset).is_file():
        errors.append(f"Missing asset: {asset}")

if errors:
    print("Documentation checks failed:")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)
print(f"PASS: {len(pages)} pages, {len(nav)} navigation entries, {link_count} local links, and SVG assets.")
print("Run `python -m mkdocs build --strict` for the full site build.")
